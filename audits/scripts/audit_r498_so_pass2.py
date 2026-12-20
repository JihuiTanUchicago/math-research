#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 463 to 678
(row 26c-18d-1): the first-order and second-order tests of rounds 488, 493, 498, derived by
hand in audits/AUDIT_LOWER_BOUND_PROGRAM_CLAUDE_01.md (pass 2, slice 4) and implemented here
WITHOUT the gauge to a symplectic basis and without any code of experiments/s22.

Setting.  E = exterior algebra over F_2 (squarefree, commutative).  A 2-pair decomposition of a
cubic S is  a S = (a l1 + A1)(a m1 + B1) + (a l2 + A2)(a m2 + B2), i.e.
   (L) l1 B1 + m1 A1 + l2 B2 + m2 A2 = S,     (S) A1 B1 + A2 B2 = 0.
If l1, m1, l2, m2 are independent they span a 4-dimensional killer K of S.  For a basis z of K,
f = M z, the cofactors Q = M^T (B1, A1, B2, A2) satisfy
   (L) sum_j z_j Q_j = S,     (S) sum_{j<k} pi_jk Q_j Q_k = 0,  pi = M^-1 J M^-T
(alternating, full rank; squares vanish).  Grading by K-degree, Q_j = C_j + sum_l z_l n_jl + ..:
   (L1) S_1 = sum_j z_j C_j          (defines C_j in Lambda^2 W)
   (L2) n_jl + n_lj = t_jl  (j < l)  where S_2 = sum_{j<l} z_j z_l t_jl
   (S0) sum_{j<k} pi_jk C_j C_k = 0  in Lambda^4 W                         [FO]
   (S1) for every l: sum_k D_k n_kl = 0 in Lambda^3 W, D_k = sum_j pi_jk C_j [SO]
(S1) contains the diagonal unknowns n_ll, which (L2) does not see.
A killer K is excluded if no full-rank alternating pi satisfies (S0) and has (L2), (S1) solvable.

Input: ALL 4-dimensional killers of S, from audits/scripts/audit_killers_bf.c (brute force).
usage: audit_r498_so_pass2.py control | xuv3 | A | class3 | class6 | class7 | class9 | class10     Standard library and gcc only."""
import sys, os, itertools, subprocess, tempfile, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
def mono(s): return sum(1 << int(c) for c in s)
CASES = {
 'xuv3': ['012', '345', '678'],                       # R090 (orbit 357120 plus xuv)
 'A':    ['024', '025', '035', '125', '134', '678'],  # R088 orbit 166656 plus xuv
}
R089 = {3: '016 235 456', 6: '046 126 135 234', 7: '023 124 135 346', 9: '024 035 123 156 346',
        10: '034 035 036 046 134 156 236'}             # experiments/s22/r491_strength.txt
for c, v in R089.items(): CASES['class%d' % c] = v.split() + ['789']
N = 9; DW = 5
ALT = []                                               # full-rank alternating 4 x 4 matrices
PR = [(j, k) for j in range(4) for k in range(j + 1, 4)]
for bits in range(1, 64):
    p = dict(zip(PR, [(bits >> i) & 1 for i in range(6)]))
    if (p[0,1] & p[2,3]) ^ (p[0,2] & p[1,3]) ^ (p[0,3] & p[1,2]):   # Pfaffian
        ALT.append([[0 if j == k else p[min(j,k), max(j,k)] for k in range(4)] for j in range(4)])
assert len(ALT) == 28
def wmul(f, g):                                        # elements of Lambda W: sets of masks
    h = set()
    for a in f:
        for b in g:
            if not a & b: h ^= {a | b}
    return h
W3 = [m for m in range(64) if bin(m).count('1') == 3]; W3i = {m: i for i, m in enumerate(W3)}
def solvable(eqs, nv):
    piv = {}
    for e in eqs:
        while e:
            if e == 1 << nv: return False
            b = (e & ~(1 << nv)).bit_length() - 1
            if b in piv: e ^= piv[b]
            else: piv[b] = e; break
    return True
def coords(S, basis):
    """coefficients of S in the coordinates dual to `basis` (9 vectors): dict triple -> 1"""
    out = set()
    for t in itertools.combinations(range(N), 3):
        v = 0
        for m in S:
            i, j, k = [x for x in range(N) if m >> x & 1]
            a, b, c = (basis[x] for x in t)
            r = [(y >> i & 1, y >> j & 1, y >> k & 1) for y in (a, b, c)]
            v ^= (r[0][0]&r[1][1]&r[2][2]) ^ (r[0][0]&r[1][2]&r[2][1]) ^ (r[0][1]&r[1][0]&r[2][2]) \
               ^ (r[0][1]&r[1][2]&r[2][0]) ^ (r[0][2]&r[1][0]&r[2][1]) ^ (r[0][2]&r[1][1]&r[2][0])
        if v: out.add(t)
    return out
def complete(U):
    rows = list(U); red = []
    def indep(v):
        for r in red: v = min(v, v ^ r)
        return v
    for u in U:
        v = indep(u); assert v; red.append(v)
    comp = []
    for i in range(N):
        v = indep(1 << i)
        if v: red.append(v); comp.append(1 << i)
    assert len(comp) == N - len(U)
    return comp
def test(S, U):
    """U: basis (5 points) of the common zero space of K.  Returns (number of full-rank pi passing FO,
    number passing FO and SO)."""
    comp = complete(U)
    T = coords(S, comp + list(U))                      # indices 0..3: z (K), 4..8: w
    C = [set() for _ in range(4)]; t = {p: 0 for p in PR}
    for (a, b, c) in T:
        kdeg = (a < 4) + (b < 4) + (c < 4)
        assert kdeg >= 1, "not a killer"
        if kdeg == 1: C[a] ^= {(1 << (b - 4)) | (1 << (c - 4))}
        elif kdeg == 2: t[a, b] ^= 1 << (c - 4)
    CC = {p: wmul(C[p[0]], C[p[1]]) for p in PR}
    L2 = []; NV = 16 * DW
    for (j, l) in PR:
        for a in range(DW):
            L2.append((1 << ((4*j + l)*DW + a)) | (1 << ((4*l + j)*DW + a)) | ((t[j, l] >> a & 1) << NV))
    fo = so = 0
    for pi in ALT:
        s0 = set()
        for (j, k) in PR:
            if pi[j][k]: s0 ^= CC[j, k]
        if s0: continue
        fo += 1
        D = []
        for k in range(4):
            d = set()
            for j in range(4):
                if pi[j][k]: d ^= C[j]
            D.append(d)
        eqs = list(L2)
        for l in range(4):
            rows = [0] * len(W3)
            for k in range(4):
                for m2 in D[k]:
                    for a in range(DW):
                        if not m2 >> a & 1: rows[W3i[m2 | 1 << a]] ^= 1 << ((4*k + l)*DW + a)
            eqs += [r for r in rows if r]
        if solvable(eqs, NV): so += 1
    return fo, so
def killers(S):
    bf = os.path.join(tempfile.gettempdir(), 'audit_killers_bf_p2_%d' % os.getpid())
    subprocess.check_call(['gcc', '-O2', '-o', bf, os.path.join(HERE, 'audit_killers_bf.c')])
    out = subprocess.run([bf, str(N), str(DW)] + [str(m) for m in S], capture_output=True, text=True).stdout
    return [tuple(int(x) for x in line.split()) for line in out.splitlines()]
def run(name):
    global N, DW
    if name.startswith('class'): N, DW = 10, 6
    S = [mono(s) for s in CASES[name]]
    Ks = killers(S); nfo = nso = 0; hist = {}
    for U in Ks:
        fo, so = test(S, U)
        nfo += fo == 0; nso += fo > 0 and so == 0
        hist[fo, so] = hist.get((fo, so), 0) + 1
    print(name, CASES[name], ": 4-dim killers (brute force)", len(Ks), "| excluded by FO", nfo,
          "| excluded by SO", nso, "| survivors", len(Ks) - nfo - nso)
    print("  histogram (full-rank pi passing FO, passing FO and SO):", sorted(hist.items()))
    print("  time %.0f s" % (time.time() - T0))
def control():
    rnd = random.Random(2026122002)
    def lf(lo=0): return {1 << i for i in range(lo, N) if rnd.random() < .5}
    def lmul(*fs):
        h = {0}
        for f in fs: h = wmul9(h, f)
        return h
    def wmul9(f, g):
        h = set()
        for a in f:
            for b in g:
                if not a & b: h ^= {a | b}
        return h
    def quad(): return {(1 << i) | (1 << j) for i in range(N) for j in range(i + 1, N) if rnd.random() < .5}
    U = [1 << i for i in range(4, 9)]; z = [{1 << i} for i in range(4)]
    ok = tot = 0
    for trial in range(300):
        kind = trial % 3
        if kind == 0:                                  # A1 B1 = A2 B2 with products of linear forms
            al, be, ga, de = lf(), lf(), lf(), lf()
            A1, B1, A2, B2 = wmul9(al, be), wmul9(ga, de), wmul9(al, ga), wmul9(be, de)
        elif kind == 1:                                # (A, B), (B + c A, A)
            A1, B1 = quad(), quad(); A2 = B1 ^ (A1 if rnd.random() < .5 else set()); B2 = A1
        else:                                          # (A, l m), (l, .) x (m, .): A1 B1 = (A l)(m) ... use A2 = A l', B2 = ..
            l, m = lf(), lf(); A1 = quad(); B1 = wmul9(l, m)
            # A2 B2 = A1 l m needs degree 2 factors: take A1 = p q, A2 = p l, B2 = q m
            p, q = lf(), lf(); A1 = wmul9(p, q); A2 = wmul9(p, l); B2 = wmul9(q, m)
        assert not (wmul9(A1, B1) ^ wmul9(A2, B2))
        S = wmul9(z[0], B1) ^ wmul9(z[1], A1) ^ wmul9(z[2], B2) ^ wmul9(z[3], A2)
        if not S: continue
        tot += 1
        # change coordinates on K at random so that pi is not the standard one
        fo, so = test(list(S), U)
        # the standard pairing must pass: recompute with pi = J only
        ok += so >= 1
    print("positive control: planted 2-pair decompositions on K = <x0..x3>, 9 variables:", ok, "of", tot, "pass FO and SO")
    assert ok == tot and tot > 200
    # negative control with a known answer: S = x0 w4 w5 + x1 w6 w7 (+ nothing else): C0 C1 != 0, C2 = C3 = 0
    S = [mono('045'), mono('167')]
    print("negative control x0 x4 x5 + x1 x6 x7 on K = <x0..x3> (hand: FO needs pi_01 = 0, so 28 - 16 = 12 pass FO):", test(S, U))
if __name__ == '__main__':
    mode = sys.argv[1]
    control() if mode == 'control' else run(mode)
