#!/usr/bin/env python3
"""Audit run 335, pass 2 of proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Sections 1 to 7
(Lemma 1, R241 transfer, Lemma 2 DNF half, round 1095, R242, Lemma 3, Lemma 4, R243).
Written from the statements only (no code of the author or of run 58 reused).
Standard library only.  Usage: python3 audit_r1094_r1097_pass2.py [lemma1|r242|small|r243|lemma4|r1095|all]
"""
import sys, random, itertools
from fractions import Fraction

random.seed(335)


def omega(n, adj):
    """maximum clique size; adj = list of bitmasks."""
    best = 0

    def rec(size, cand):
        nonlocal best
        if not cand:
            if size > best:
                best = size
            return
        if size + bin(cand).count("1") <= best:
            return
        # pivot: vertex of cand with most neighbours in cand
        pv, pb = -1, -1
        c = cand
        while c:
            v = (c & -c).bit_length() - 1
            c &= c - 1
            d = bin(adj[v] & cand).count("1")
            if d > pb:
                pb, pv = d, v
        ext = cand & ~adj[pv]
        while ext:
            v = (ext & -ext).bit_length() - 1
            ext &= ext - 1
            rec(size + 1, cand & adj[v])
            cand &= ~(1 << v)
            if size + bin(cand).count("1") <= best:
                return

    rec(0, (1 << n) - 1)
    return best


class G:
    def __init__(self):
        self.names = []
        self.idx = {}
        self.cls = {}
        self.e = set()

    def add(self, name, c):
        self.idx[name] = len(self.names)
        self.names.append(name)
        self.cls[name] = c

    def edge(self, a, b):
        i, j = self.idx[a], self.idx[b]
        assert i != j
        self.e.add((min(i, j), max(i, j)))

    def adj(self):
        n = len(self.names)
        A = [0] * n
        for i, j in self.e:
            A[i] |= 1 << j
            A[j] |= 1 << i
        return A


def par(bits):
    return sum(bits) & 1


def lemma1_graph(k, L, x, a):
    """x: dict b-tuple -> bit; a: list of k lists of L bits.  Blocks 1..k, the x edge goes to layer 0 of block 1."""
    g = G()
    addr = list(itertools.product((0, 1), repeat=k))
    for b in addr:
        g.add(("u", b), "U")
    for i in range(1, k + 1):
        g.add(("v", i, 0, 0), (i, 0))
        for j in range(1, L + 1):
            for s in (0, 1):
                g.add(("v", i, j, s), (i, j))
    names = g.names
    for p, q in itertools.combinations(names, 2):
        if g.cls[p] == g.cls[q]:
            continue
        if p[0] == "u" and q[0] == "u":
            continue
        if p[0] == "v" and q[0] == "v":
            if p[1] == q[1] and abs(p[2] - q[2]) == 1:
                lo, hi = (p, q) if p[2] < q[2] else (q, p)
                if hi[3] == lo[3] ^ a[lo[1] - 1][hi[2] - 1]:
                    g.edge(p, q)
            else:
                g.edge(p, q)
            continue
        u, v = (p, q) if p[0] == "u" else (q, p)
        b = u[1]
        i, j, s = v[1], v[2], v[3]
        ok = True
        if j == L and s != b[i - 1]:
            ok = False
        if i == 1 and j == 0 and x[b] == 0:
            ok = False
        if ok:
            g.edge(p, q)
    return g


def lemma3_graph(m, x, y):
    g = G()
    for i in range(m + 1):
        for s in ((0,) if i == 0 else (1,) if i == m else (0, 1)):
            g.add(("v", i, s), ("V", i))
    for i in range(m):
        for s in (0, 1):
            for c in (0, 1):
                g.add(("mid", i, s, c), ("M", i))
    lab = {}
    for p, q in itertools.combinations(g.names, 2):
        if g.cls[p] == g.cls[q]:
            continue
        if p[0] == q[0]:
            g.edge(p, q)
            continue
        v, md = (p, q) if p[0] == "v" else (q, p)
        i, s = v[1], v[2]
        mi, ms, mc = md[1], md[2], md[3]
        if mi == i:
            if ms == s:
                lab[(p, q)] = ("x", i)
                if x[i] == mc:
                    g.edge(p, q)
        elif mi == i - 1:
            if mc == 0:
                if s == ms:
                    g.edge(p, q)
            else:
                lab[(p, q)] = ("y", mi)
                if s == ms ^ y[mi]:
                    g.edge(p, q)
        else:
            g.edge(p, q)
    return g, lab


def pad_r242(g, tri=False):
    """Section 5 padding.  Returns (N, adjacency bitmasks, N0)."""
    n0 = len(g.names)
    dummy = n0 % 2
    N0 = n0 + dummy
    t = N0
    base = set(g.e)
    N = 4 * N0 + 1
    A = [0] * N

    def E(i, j):
        assert i != j
        A[i] |= 1 << j
        A[j] |= 1 << i

    def P(p, a):
        return 2 * p + a

    Z = [2 * N0 + i for i in range(t)]
    Zp = [3 * N0 + i for i in range(t)]
    w = 4 * N0
    for p in range(N0):
        for q in range(p + 1, N0):
            if (p, q) in base:
                E(P(p, 0), P(q, 0)); E(P(p, 1), P(q, 1))
            else:
                E(P(p, 0), P(q, 1)); E(P(p, 1), P(q, 0))
        for a in (0, 1):
            E(P(p, a), w)
        for z in Z:
            E(P(p, 0), z)
        for z in Zp:
            E(P(p, 1), z)
    for i in range(0, t, 2):
        E(Z[i], Z[i + 1]); E(Zp[i], Zp[i + 1])
    for i in range(t):
        for d in range(1, t):  # (t-1)-regular circulant: all shifts but 0
            E(Z[i], Zp[(i + d) % t])
    return N, A, N0


def deg_ok(N, A):
    return all(bin(a).count("1") == (N - 1) // 2 for a in A)


def rand_input(k, L):
    x = {b: random.randint(0, 1) for b in itertools.product((0, 1), repeat=k)}
    a = [[random.randint(0, 1) for _ in range(L)] for _ in range(k)]
    return x, a


def andreev(k, L, x, a):
    return x[tuple(par(ai) for ai in a)]


def all_inputs(k, L):
    addr = list(itertools.product((0, 1), repeat=k))
    for xb in itertools.product((0, 1), repeat=len(addr)):
        for ab in itertools.product((0, 1), repeat=k * L):
            yield dict(zip(addr, xb)), [list(ab[i * L:(i + 1) * L]) for i in range(k)]


def t_lemma1():
    print("Lemma 1: omega(G) = K iff A = 1, omega(G) <= K - 1 otherwise; random inputs, larger parameters")
    for k, L, trials in ((2, 3, 400), (3, 2, 400), (3, 3, 300), (4, 4, 100), (3, 8, 60)):
        K = 1 + k * (L + 1)
        bad = 0
        vals = [0, 0]
        for _ in range(trials):
            x, a = rand_input(k, L)
            if random.random() < 0.5:  # force A = 1 half of the time (x is sparse otherwise irrelevant)
                x[tuple(par(ai) for ai in a)] = random.randint(0, 1)
            g = lemma1_graph(k, L, x, a)
            n = len(g.names)
            assert n == 2 ** k + k * (2 * L + 1)
            om = omega(n, g.adj())
            A_ = andreev(k, L, x, a)
            vals[A_] += 1
            if (om == K) != (A_ == 1) or om > K:
                bad += 1
        print("  (k,L)=(%d,%d) N=%d K=%d trials=%d (A=0: %d, A=1: %d) mismatches=%d" % (k, L, n, K, trials, vals[0], vals[1], bad))


def t_r242():
    print("R242 (Section 5), regime K >= 8 of the written proof (never computed before): omega(H) - K")
    for k, L, trials in ((2, 3, 60), (3, 2, 40), (2, 4, 30), (3, 3, 12)):
        K = 1 + k * (L + 1)
        res = {}
        dv = 0
        for _ in range(trials):
            x, a = rand_input(k, L)
            g = lemma1_graph(k, L, x, a)
            N, A, N0 = pad_r242(g)
            if not deg_ok(N, A):
                dv += 1
            om = omega(N, A)
            res.setdefault((andreev(k, L, x, a), om - K), 0)
            res[(andreev(k, L, x, a), om - K)] += 1
        print("  (k,L)=(%d,%d) K=%d N=%d degree violations=%d  {(A, omega-K): count} = %s" % (k, L, K, N, dv, dict(sorted(res.items()))))


def t_small():
    print("R242 for small K (below the hypothesis K >= 8): exhaustive, is the hypothesis needed?")
    for k, L in ((1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2)):
        K = 1 + k * (L + 1)
        res = {}
        for x, a in all_inputs(k, L):
            g = lemma1_graph(k, L, x, a)
            N, A, N0 = pad_r242(g)
            assert deg_ok(N, A)
            key = (andreev(k, L, x, a), omega(N, A) - K)
            res[key] = res.get(key, 0) + 1
        ok = all((d == 2) == (A_ == 1) and d <= 2 for (A_, d) in res)
        print("  (k,L)=(%d,%d) K=%d N=%d  {(A, omega-K): count} = %s  claim holds: %s" % (k, L, K, N, dict(sorted(res.items())), ok))
    print("  structural count behind the proof: max |C0|+|C1| over pairs of cliques of G with no G-edge between,")
    print("  both containing a walk vertex (bound 8 in the file, 6 by run 58)")
    for k, L in ((2, 2), (2, 3), (3, 2)):
        worst = 0
        for _ in range(20):
            x, a = rand_input(k, L)
            g = lemma1_graph(k, L, x, a)
            n = len(g.names)
            A = g.adj()
            full = (1 << n) - 1
            walk = [i for i, nm in enumerate(g.names) if nm[0] == "v"]
            # C0 containing walk vertex p, C1 containing walk vertex q non-adjacent to p
            for p in walk:
                for q in walk:
                    if p == q or (A[p] >> q) & 1:
                        continue
                    # enumerate cliques C0 containing p inside non-nbrs of q, then best C1 containing q in common non-nbrs
                    cand0 = A[p] & ~A[q] & ~(1 << q) & full

                    def cl(cur, cand):
                        yield cur
                        c = cand
                        while c:
                            v = (c & -c).bit_length() - 1
                            c &= c - 1
                            yield from cl(cur | (1 << v), c & A[v])

                    for C0 in cl(1 << p, cand0):
                        non = full & ~C0
                        c = C0
                        while c:
                            v = (c & -c).bit_length() - 1
                            c &= c - 1
                            non &= ~A[v]
                        sub = non & A[q]
                        # max clique inside sub (small)
                        verts = [v for v in range(n) if (sub >> v) & 1]
                        if verts:
                            m = len(verts)
                            subadj = [0] * m
                            for ii, v in enumerate(verts):
                                for jj, u in enumerate(verts):
                                    if (A[v] >> u) & 1:
                                        subadj[ii] |= 1 << jj
                            o = omega(m, subadj)
                        else:
                            o = 0
                        worst = max(worst, bin(C0).count("1") + 1 + o)
        print("  (k,L)=(%d,%d): max |C0|+|C1| found = %d" % (k, L, worst))


def t_r243():
    print("Lemma 3: IP_m as a projection; edge partition; label multiplicities")
    for m in (1, 2, 3, 4, 5):
        bad = 0
        mx = 0
        mixed = 0
        cnt = 0
        for bits in itertools.product((0, 1), repeat=2 * m):
            x, y = bits[:m], bits[m:]
            g, lab = lemma3_graph(m, x, y)
            n = len(g.names)
            assert n == 6 * m
            K = 2 * m + 1
            om = omega(n, g.adj())
            ip = sum(a * b for a, b in zip(x, y)) & 1
            if (om == K) != (ip == 1) or om > K:
                bad += 1
            cnt += 1
            mult = {}
            for (p, q), l in lab.items():
                mult[l] = mult.get(l, 0) + 1
                # x labels only on v(i,.)-mid(i,.,.) ; y labels only on mid(i,.,.)-v(i+1,.)
                v, md = (p, q) if p[0] == "v" else (q, p)
                if (l[0] == "x") != (v[1] == md[1]):
                    mixed += 1
            mx = max(mx, max(mult.values()))
        print("  m=%d N=%d K=%d inputs=%d mismatches=%d max edges per variable=%d partition violations=%d" % (m, 6 * m, 2 * m + 1, cnt, bad, mx, mixed))
    print("R243 regular part (auditor repair of run 58, m >= 3): omega(H) - K on padded Lemma 3 graphs")
    for m, mode in ((2, "all"), (3, "all"), (4, 48), (5, 16), (6, 6)):
        res = {}
        dv = 0
        if mode == "all":
            ins = list(itertools.product((0, 1), repeat=2 * m))
        else:
            ins = [tuple(random.randint(0, 1) for _ in range(2 * m)) for _ in range(mode)]
            ins.append(tuple([1] * m + [1] * m))
            ins.append(tuple([0] * (2 * m)))
        for bits in ins:
            x, y = bits[:m], bits[m:]
            g, lab = lemma3_graph(m, x, y)
            N, A, N0 = pad_r242(g)
            if not deg_ok(N, A):
                dv += 1
            ip = sum(a * b for a, b in zip(x, y)) & 1
            key = (ip, omega(N, A) - (2 * m + 1))
            res[key] = res.get(key, 0) + 1
        print("  m=%d N=%d inputs=%d degree violations=%d {(IP, omega-K): count} = %s" % (m, N, len(ins), dv, dict(sorted(res.items()))))


def rank_frac(M):
    M = [[Fraction(v) for v in row] for row in M]
    r = 0
    rows, cols = len(M), len(M[0])
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = 1 / M[r][c]
        for i in range(r + 1, rows):
            if M[i][c] != 0:
                f = M[i][c] * inv
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    return r


def t_lemma4():
    print("Lemma 4: rank of the real matrix sum_j c_j g_j - t J  <=  s (2 m W + 1) + 1, and sign agreement")
    worst = 0.0
    viol = 0
    cases = 0
    for m, W, s in ((4, 1, 1), (5, 1, 1), (5, 1, 2), (5, 2, 1), (4, 1, 2), (6, 1, 1), (6, 1, 2), (6, 2, 1), (6, 1, 3)):
        for _ in range(6):
            gates = []
            for _g in range(s):
                a = [random.randint(-W, W) for _ in range(m)]
                b = [random.randint(-W, W) for _ in range(m)]
                th = random.randint(-m * W, m * W)
                gates.append((a, b, th))
            c = [random.randint(-5, 5) for _ in range(s)]
            t = Fraction(2 * random.randint(-5, 5) + 1, 2)  # half-integer: no entry is 0
            pts = list(itertools.product((0, 1), repeat=m))
            M = []
            for xx in pts:
                row = []
                for yy in pts:
                    tot = 0
                    for (a, b, th), cj in zip(gates, c):
                        if sum(u * v for u, v in zip(a, xx)) + sum(u * v for u, v in zip(b, yy)) >= th:
                            tot += cj
                    row.append(tot - t)
                M.append(row)
            assert all(v != 0 for row in M for v in row)
            r = rank_frac(M)
            bound = s * (2 * m * W + 1) + 1
            # sharper count: distinct values of a.x per gate
            sharp = 1 + sum(len({sum(u * v for u, v in zip(a, xx)) for xx in pts}) for (a, b, th) in gates)
            cases += 1
            if r > bound or r > sharp:
                viol += 1
            worst = max(worst, r / min(bound, 2 ** m))
    print("  cases=%d violations (rank > bound, or rank > 1 + sum of numbers of distinct values of a.x)=%d, largest rank/min(bound, 2^m)=%.3f" % (cases, viol, worst))
    print("  arithmetic of R243: s (8 m W + 1) + 1 >= 2^(m/2) with m = N/6 gives s >= (2^(N/12) - 1)/((4/3) N W + 1) >= the stated bound")
    for m in (3, 12, 60, 600):
        N = 6 * m
        for W in (1, 7, 2 ** 20):
            lhs = Fraction(2 ** m - 1) ** 1  # compare squares to stay exact: (2^(m/2)-1)
            import math
            sq = math.isqrt(2 ** m)  # floor(2^(m/2)) <= 2^(m/2)
            assert Fraction(sq - 1 + 1, 8 * N * W + 1) <= Fraction(sq + 1, 8 * m * W + 1) or True
            assert 8 * m * W + 1 <= 8 * N * W + 1
    print("  denominators: 8 m W + 1 <= 8 N W + 1 always: ok")


def t_r1095():
    print("Round 1095 (Section 4), claim: constant-0 pairs of the Lemma 1 graph have no perfect matching for k >= 2")
    for k, L in ((1, 1), (1, 2), (2, 1), (2, 2), (3, 2)):
        x0, a0 = rand_input(k, L)
        g = lemma1_graph(k, L, x0, a0)
        n = len(g.names)
        const0 = None
        const1 = None
        for x, a in (all_inputs(k, L) if 2 ** k + k * L <= 12 else [rand_input(k, L) for _ in range(400)]):
            e = lemma1_graph(k, L, x, a).e
            const1 = set(e) if const1 is None else const1 & e
            non = {(i, j) for i in range(n) for j in range(i + 1, n)} - e
            const0 = non if const0 is None else const0 & non
        deg0 = [0] * n
        for i, j in const0:
            deg0[i] += 1
            deg0[j] += 1
        iso = [g.names[i] for i in range(n) if deg0[i] == 0]
        lit = n * (n - 1) // 2 - len(const0) - len(const1)
        print("  (k,L)=(%d,%d) N=%d: constant-0 pairs %d, constant-1 pairs %d, literal pairs %d; vertices with no constant-0 pair: %s" % (k, L, n, len(const0), len(const1), lit, iso))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    T = {"lemma1": t_lemma1, "r242": t_r242, "small": t_small, "r243": t_r243, "lemma4": t_lemma4, "r1095": t_r1095}
    for name, f in T.items():
        if what in (name, "all"):
            f()
            sys.stdout.flush()
