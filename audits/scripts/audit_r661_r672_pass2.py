#!/usr/bin/env python3
"""Audit run 326: pass 2 of rounds 661 to 672 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md
(rows 26c-21t, 26c-21u).  Written from the statements; imports no earlier script.
Needs the binary built from audit_r661_r672_qf2_pass2.c (path in argv[1]).
Usage: python3 -u audit_r661_r672_pass2.py /path/to/qf2 [tests, e.g. 456]
"""
import sys, random, itertools, subprocess
from fractions import Fraction
QF2 = sys.argv[1]
random.seed(326)

def compress(Z):
    Z = sorted(set(Z)); maps = []
    for f in range(3):
        vals = sorted({x[f] for x in Z}); maps.append({v: i for i, v in enumerate(vals)})
    return [tuple(maps[f][x[f]] for f in range(3)) for x in Z]

def Qge_batch(jobs):
    """jobs: list of (Z, r) -> list of 0/1 (-1 if too large)"""
    s = []
    for Z, r in jobs:
        Z = compress(Z); n = [max(x[f] for x in Z) + 1 for f in range(3)]
        # put the largest dimension last (the solver enumerates the first two)
        order = sorted(range(3), key=lambda f: n[f])
        Z = [tuple(x[f] for f in order) for x in Z]; n = [n[f] for f in order]
        s.append("%d %d %d %d %d" % (n[0], n[1], n[2], r, len(Z)))
        s += ["%d %d %d" % x for x in Z]
    out = subprocess.run([QF2], input="\n".join(s) + "\n", capture_output=True, text=True).stdout.split()
    return [int(t) for t in out]

def vdeg(Z):
    d = {}
    for x in Z:
        for f in range(3): d[(f, x[f])] = d.get((f, x[f]), 0) + 1
    return d
def adj(x, y): return x != y and any(x[f] == y[f] for f in range(3))
def centres(Z):
    d = vdeg(Z); return [x for x in Z if all(d[(f, x[f])] >= 2 for f in range(3))]
def indep_sets(Z):
    Z = list(Z)
    def rec(i, cur):
        if i == len(Z): yield tuple(cur); return
        yield from rec(i + 1, cur)
        if all(not adj(Z[i], y) for y in cur):
            cur.append(Z[i]); yield from rec(i + 1, cur); cur.pop()
    yield from rec(0, [])
def alpha(Z): return max(len(I) for I in indep_sets(Z))
def induced(Z, I):
    box = [set(x[f] for x in I) for f in range(3)]; Is = set(I)
    return all(x in Is or not all(x[f] in box[f] for f in range(3)) for x in Z)
def nu_ind(Z):
    return max((len(I) for I in indep_sets(Z) if induced(Z, I)), default=0)

def tight(Z):
    """rational test: injective labels with u_a + u_b + u_c = 0 on Z exist"""
    vals = sorted({(f, x[f]) for x in Z for f in range(3)}); idx = {v: i for i, v in enumerate(vals)}
    n = len(vals); rows = []
    for x in Z:
        r = [Fraction(0)] * n
        for f in range(3): r[idx[(f, x[f])]] = Fraction(1)
        rows.append(r)
    piv = []; rk = 0
    for c in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]; pv = rows[rk][c]; rows[rk] = [t / pv for t in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                q = rows[i][c]; rows[i] = [s - q * t for s, t in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for fc in free:
        v = [Fraction(0)] * n; v[fc] = Fraction(1)
        for i, c in enumerate(piv): v[c] = -rows[i][fc]
        basis.append(v)
    for (f, a), (g, b) in itertools.combinations(vals, 2):
        if f == g and all(v[idx[(f, a)]] == v[idx[(g, b)]] for v in basis): return False
    return True

def random_support(m, n, need_private):
    for _ in range(10000):
        Z = set()
        while len(Z) < m: Z.add(tuple(random.randrange(n) for _ in range(3)))
        Z = compress(Z); d = vdeg(Z)
        if max(d.values()) > 2: continue
        if need_private and centres(Z): continue
        return Z
    return None

# ---------- T1: R143 (Q = alpha when value degree <= 2 and every cell has a private value)
def t1():
    jobs = []; meta = []; doubled = 0; nontight = 0
    for trial in range(140):
        m = random.choice([3, 4, 5, 6]); Z = random_support(m, random.choice([3, 4]), True)
        if Z is None: continue
        n = [max(x[f] for x in Z) + 1 for f in range(3)]
        al = alpha(Z)
        if sorted(n)[0] + sorted(n)[1] > 9 or al + 1 > 3 and (sorted(n)[0] + sorted(n)[1]) * (al + 1) > 30: continue
        if any(sum(x[f] == y[f] for f in range(3)) >= 2 for x, y in itertools.combinations(Z, 2)): doubled += 1
        if not tight(Z): nontight += 1
        assert nu_ind(Z) == al
        jobs.append((Z, al)); jobs.append((Z, al + 1)); meta.append((Z, al))
    res = Qge_batch(jobs); bad = 0; skipped = 0
    for i, (Z, al) in enumerate(meta):
        lo, hi = res[2 * i], res[2 * i + 1]
        if lo == -1 or hi == -1: skipped += 1; continue
        if not (lo == 1 and hi == 0): bad += 1; print("  R143 VIOLATION", Z, al, lo, hi)
    print("T1 R143 over F2: %d supports (%d with a doubled pair, %d not tight), skipped %d, violations %d"
          % (len(meta), doubled, nontight, skipped, bad))
    Z4 = [(0, 0, 1), (0, 1, 1), (1, 0, 0), (1, 1, 0)]
    print("   control (run 171 M1, no private values): alpha", alpha(Z4), "Q>=2:", Qge_batch([(Z4, 2)])[0], "Q>=1:", Qge_batch([(Z4, 1)])[0])

# ---------- T2: nu_ind facts (a), (b) of R145 and the two facts in R144
def t2():
    n145 = n144 = 0; bad = 0; sup = 0
    for trial in range(1500):
        Z = random_support(random.choice([5, 6, 7, 8, 9]), random.choice([4, 5, 6]), False)
        if Z is None: continue
        C = set(centres(Z))
        if not C: continue
        sup += 1; nu = nu_ind(Z)
        cl = all(not adj(x, y) for x, y in itertools.combinations(C, 2))
        for z in C:
            N = [y for y in Z if adj(y, z)]
            if any(y not in C for y in N):          # hypothesis of L*
                vals = []
                for y in N:
                    Zy = [x for x in Z if x != y and not (y in C and x == z)]
                    vals.append(nu_ind(Zy))
                n145 += 1
                if max(vals) > nu or nu > max(vals): bad += 1; print("  R145 (a)/(b) VIOLATION", Z, z)
            if cl:
                vals = [nu_ind([x for x in Z if x != y]) for y in N]
                n144 += 1
                if max(vals) > nu or nu > max(vals): bad += 1; print("  R144 VIOLATION", Z, z)
    print("T2 nu_ind(Z) = max_y nu_ind(Z_y) and nu_ind(Z_y) <= nu_ind(Z): %d supports with a centre, %d centres (L* form), %d centres (Z_cl form), violations %d"
          % (sup, n145, n144, bad))

# ---------- T3: R136 gadgets built from the definition of round 644
def gadget(clauses):
    """clauses: list of 3 literals (var, sign); returns support, sum 2k, cell names"""
    occ = {}
    for ci, cl in enumerate(clauses):
        for i, (v, s) in enumerate(cl): occ.setdefault(v, []).append((ci, i, s))
    edges = []  # (cell1, cell2, colour)
    for v, L in occ.items():
        k = len(L); n = 4 * k; free = {}
        for j, (ci, i, s) in enumerate(L):
            t = 4 * j + 1 if s else 4 * j
            free[t] = i; edges.append((("c", ci), ("v", v, t), i))
        col = [None] * n          # col[t] = colour of edge t -- t+1
        def ok(t):
            a, b = col[(t - 1) % n], col[t]      # edges at vertex t
            if a is None or b is None: return True
            return a != b and (t not in free or free[t] not in (a, b))
        def rec(t):
            if t == n: return ok(0)
            for c in range(3):
                col[t] = c
                if ok(t) and rec(t + 1): return True
            col[t] = None; return False
        assert rec(0)
        for t in range(n): edges.append((("v", v, t), ("v", v, (t + 1) % n), col[t]))
    cells = sorted({e[0] for e in edges} | {e[1] for e in edges}, key=str)
    val = {c: [None] * 3 for c in cells}; cnt = [0, 0, 0]
    for x, y, c in edges:
        assert val[x][c] is None and val[y][c] is None      # proper colouring
        val[x][c] = val[y][c] = cnt[c]; cnt[c] += 1
    for x in cells:
        for c in range(3):
            if val[x][c] is None: val[x][c] = cnt[c]; cnt[c] += 1
    Z = [tuple(val[x]) for x in cells]
    return Z, sum(2 * len(L) for L in occ.values()), cells

def components(Z):
    Z = list(Z); seen = set(); comps = []
    for x in Z:
        if x in seen: continue
        comp = [x]; seen.add(x); i = 0
        while i < len(comp):
            for y in Z:
                if y not in seen and adj(comp[i], y): seen.add(y); comp.append(y)
            i += 1
        comps.append(comp)
    return comps

def t3():
    forms = [[[(0, 1), (1, 1), (2, 1)]],
             [[(0, 1), (1, 0), (2, 1)]],
             [[(0, 1), (1, 1), (2, 1)], [(0, 0), (1, 1), (3, 0)]],
             [[(0, 1), (1, 1), (2, 1)], [(3, 0), (4, 1), (5, 0)]]]
    # (a 3-clause gadget, 39 cells, did not finish with this brute force within the time box of run 326; removed)
    for F in forms:
        Z, s2k, cells = gadget(F); C = set(centres(Z)); d = vdeg(Z)
        zstar = all(any(x not in C for x in comp) for comp in components(Z))
        zcl = all(not adj(x, y) for x, y in itertools.combinations(C, 2))
        clause_cells = [Z[i] for i, c in enumerate(cells) if c[0] == "c"]
        attach = [x for x in C if x not in clause_cells]
        al = nu = 0
        for I in indep_sets(Z):
            if len(I) > al: al = len(I)
            if len(I) > nu and induced(Z, I): nu = len(I)
        print("T3 gadget, %d clause(s): %d cells, max value degree %d, tight %s, in Z* %s, in Z_cl %s, clause cells all centres %s, #attachment centres %d (= 3 x clauses: %s), sum 2k = %d, nu_ind = %d, alpha = max_P nu_ind(P) = %d"
              % (len(F), len(Z), max(d.values()), tight(Z), zstar, zcl, all(x in C for x in clause_cells),
                 len(attach), len(attach) == 3 * len(F), s2k, nu, al))

# ---------- T4: W8 (F061) and the merged support of round 668
def t4():
    W8 = [(3, 1, 3), (0, 0, 0), (1, 3, 1), (0, 2, 3), (1, 2, 2), (2, 1, 2), (3, 0, 1), (2, 3, 0)]
    d = vdeg(W8); deg = sorted(sum(adj(x, y) for y in W8) for x in W8)
    lin = all(sum(x[f] == y[f] for f in range(3)) <= 1 for x, y in itertools.combinations(W8, 2))
    # Wagner graph = Moebius ladder on 8 vertices: 3-regular, 12 edges, has a Hamiltonian cycle whose chords join antipodes
    wag = False
    for p in itertools.permutations(W8[1:]):
        cyc = [W8[0]] + list(p)
        if all(adj(cyc[i], cyc[(i + 1) % 8]) for i in range(8)) and all(adj(cyc[i], cyc[i + 4]) for i in range(4)): wag = True; break
    print("T4 W8: every value in exactly two cells %s, degrees %s, linear %s, Moebius-ladder (Wagner) %s, alpha %d, nu_ind %d, tight %s, centres %d"
          % (set(d.values()) == {2}, deg, lin, wag, alpha(W8), nu_ind(W8), tight(W8), len(centres(W8))))
    M = [(0, 0, 0), (0, 0, 3), (1, 0, 2), (1, 3, 1), (2, 0, 1), (2, 1, 2), (2, 1, 3), (2, 3, 0)]
    # is M the image of W8 under merging a: 3 -> 2 and b: 2 -> 0 (up to renaming of values)?
    img = compress([(2 if x[0] == 3 else x[0], 0 if x[1] == 2 else x[1], x[2]) for x in W8])
    iso = any(sorted((pa[x[0]], pb[x[1]], pc[x[2]]) for x in img) == sorted(compress(M))
              for pa in itertools.permutations(range(3)) for pb in itertools.permutations(range(3)) for pc in itertools.permutations(range(4)))
    r = Qge_batch([(W8, 3), (M, 3), (M, 4), (img, 3)])
    print("   Q(W8) >= 3 over F2: %d; merged support of round 668: nu_ind %d, Q >= 3: %d; my merge a:3->2, b:2->0 of W8: 8 distinct cells %s, same support up to renaming %s, nu_ind %d, Q >= 3: %d"
          % (r[0], nu_ind(M), r[1], len(set(img)) == 8, iso, nu_ind(img), r[3]))

# ---------- T5: example of round 671, over F2 and with signs over F3, F5, F7
def t5():
    for q in (2, 3, 5, 7):
        T = {}
        def add(x, c):
            T[x] = (T.get(x, 0) + c) % q
        for i in range(5): add((i, i, i), 1)
        # a = b2 = g2 = e2, b = d = e = e4, g = e3, z = e1, h = e0 ; C = a b g + a b2 g2 + d b e + z h g
        for x in [(2, 4, 3), (2, 2, 2), (4, 4, 4), (1, 0, 3)]: add(x, -1)
        supp = sorted(x for x, c in T.items() if c)
        # restriction: factor 1: e1 -> f1, e2 -> -f1, e0 -> f0, e3 -> f2, e4 -> 0 ; factor 2: e0 -> g0', e4 -> g0', e1 -> g1, e3 -> g2, e2 -> 0 ; factor 3: e0, e1, e3 kept
        A = {0: (0, 1), 1: (1, 1), 2: (1, -1), 3: (2, 1)}
        B = {0: (0, 1), 4: (0, 1), 1: (1, 1), 3: (2, 1)}
        Cm = {0: (0, 1), 1: (1, 1), 3: (2, 1)}
        out = {}
        for (a, b, c), co in T.items():
            if co and a in A and b in B and c in Cm:
                key = (A[a][0], B[b][0], Cm[c][0]); out[key] = (out.get(key, 0) + co * A[a][1] * B[b][1] * Cm[c][1]) % q
        out = {k: v for k, v in out.items() if v}
        # out should be a tensor with 3 cells in pairwise distinct coordinates (equivalent to <3>)
        ks = list(out); diag = len(ks) == 3 and all(len({k[f] for k in ks}) == 3 for f in range(3))
        print("T5 round 671 example over F%d: support of <5> - C = %s ; image under the merge restriction: %s ; equivalent to <3>: %s" % (q, supp, out, diag))

# ---------- T6: claw lemma at r = 4 over F2 (Q(<4> - C) >= 2 for claw-patterned C), and kill-triple list
def t6():
    # the kill triples: one vector per factor hitting all four cells, cells as symbols
    cells = [("a", "b", "g"), ("a", "b2", "g2"), ("d", "b", "e"), ("z", "h", "g")]
    trip = [(u, v, w) for u in "a d z".split() for v in "b b2 h".split() for w in "g g2 e".split()
            if all(c[0] == u or c[1] == v or c[2] == w for c in cells)]
    print("T6 kill triples found by enumeration:", trip)
    jobs = []; tensors = []; nocover = 0
    def vec(): return random.randrange(16)
    for trial in range(4000):
        if trial % 2: a, b, g, b2, g2, d, e, z, h = [vec() for _ in range(9)]
        else: a, b, g, b2, g2, d, e, z, h = [1 << random.randrange(4) if random.random() < .7 else vec() for _ in range(9)]
        T = set()
        def addrk1(u, v, w):
            for i in range(4):
                if u >> i & 1:
                    for j in range(4):
                        if v >> j & 1:
                            for k in range(4):
                                if w >> k & 1: T.symmetric_difference_update({(i, j, k)})
        for i in range(4): T.symmetric_difference_update({(i, i, i)})
        addrk1(a, b, g); addrk1(a, b2, g2); addrk1(d, b, e); addrk1(z, h, g)
        if not (a & b & g): nocover += 1
        if not T: tensors.append(None); continue
        tensors.append(sorted(T))
    uniq = sorted({tuple(t) for t in tensors if t})
    # Q >= 2 needs every flattening of rank >= 2; compress may shrink formats
    res = Qge_batch([(list(t), 2) for t in uniq])
    fail = [t for t, r in zip(uniq, res) if r != 1]
    print("   claw lemma r = 4 over F2: %d random claw images (%d with the centre covering no diagonal index), %d distinct nonzero tensors <4> - C, %d zero, failures of Q >= 2: %d"
          % (len(tensors), nocover, len(uniq), sum(t is None for t in tensors), len(fail)))
    for t in fail[:5]: print("   FAIL", t)

sel = sys.argv[2] if len(sys.argv) > 2 else "123456"
for i, f in enumerate((t1, t2, t3, t4, t5, t6)):
    if str(i + 1) in sel: f(); sys.stdout.flush()
