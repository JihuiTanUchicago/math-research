# Audit run 323, pass 2 of row 26c-21n: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 627 to 630.
# Written from the text; the only author code reused is the sample generator (needed to obtain the same sample).
# Run from the repository root: python3 audits/scripts/audit_r627_r630_pass2.py
import re, random, itertools, subprocess, sys, os
from fractions import Fraction
D = 'experiments/s22/'

# ---------- t1: stored outputs of rounds 627, 628 ----------
def parse(f):
    out = []
    for l in open(D + f):
        m = re.match(r'\|H\|=(\d+) nu_ind=(\d+) Q=(\d+)(\+?) nu=(\d+)', l)
        if m: out.append(dict(h=int(m[1]), ni=int(m[2]), Q=int(m[3]), nu=int(m[5])))
    return out
files = ['r627_tight_a.txt', 'r627_tight_b.txt', 'r628_a.txt', 'r628_b.txt']
data = {f: parse(f) for f in files}
for f in files:
    d = data[f]
    print('t1: %-18s cases %3d  Q = nu_ind %3d  Q < nu %2d  nu_ind < Q %d' % (
        f, len(d), sum(x['Q'] == x['ni'] for x in d), sum(x['Q'] < x['nu'] for x in d), sum(x['ni'] < x['Q'] for x in d)))

# ---------- independent invariants ----------
def matchings(H):
    # all matchings (as index tuples) by depth first search
    res = [()]
    def rec(i, cur, used):
        for j in range(i, len(H)):
            e = H[j]
            if all(e[f] not in used[f] for f in range(3)):
                for f in range(3): used[f].add(e[f])
                res.append(cur + (j,)); rec(j + 1, cur + (j,), used)
                for f in range(3): used[f].discard(e[f])
    rec(0, (), [set(), set(), set()])
    return res
def nu_and_nuind(H):
    best = bi = 0
    for M in matchings(H):
        best = max(best, len(M))
        box = [{H[j][f] for j in M} for f in range(3)]
        inside = sum(1 for e in H if all(e[f] in box[f] for f in range(3)))
        if inside == len(M): bi = max(bi, len(M))
    return best, bi
def tau(H):
    verts = sorted({(f, e[f]) for e in H for f in range(3)})
    def rec(E, budget):
        if not E: return True
        if budget == 0: return False
        e = E[0]
        return any(rec([g for g in E if g[f] != e[f]], budget - 1) for f in range(3))
    k = 0
    while not rec(list(H), k): k += 1
    return k
def gen(seed, n, tr):
    rng = random.Random(seed); out = []
    for t in range(tr):
        A = sorted(rng.sample(range(3*n), n)); B = sorted(rng.sample(range(3*n), n)); K = rng.randrange(2*n, 6*n)
        Cv = sorted({K-a-b for a in A for b in B if 0 <= K-a-b < 3*n})
        if len(Cv) > n: Cv = sorted(rng.sample(Cv, n))
        H = [(A.index(a), B.index(b), Cv.index(K-a-b)) for a in A for b in B if (K-a-b) in Cv]
        H = [e for e in H if rng.random() < 0.7]
        if len(H) < 2: continue
        out.append((H, n))
    return out

# ---------- t2: the 231 supports of round 629 with Q taken from the stored outputs ----------
table = {}; rows = []
for (seed, n, tr), f in zip([(1, 4, 40), (2, 5, 25), (11, 5, 66), (12, 4, 111)], files):
    g = gen(seed, n, tr); d = data[f]
    assert len(g) <= len(d)
    for (H, n_), x in zip(g, d):
        v, vi = nu_and_nuind(H); t = tau(H)
        assert (len(H), vi, v) == (x['h'], x['ni'], x['nu']), 'alignment with the stored output fails'
        assert vi <= x['Q'] <= v <= t
        table[(vi, v, t)] = table.get((vi, v, t), 0) + 1
        rows.append((H, n_, vi, v, t, x['Q']))
print('t2: regenerated sample: %d supports, aligned with the stored outputs (|H|, nu_ind, nu equal line by line)' % len(rows))
print('t2: (nu_ind, nu, tau) counts:', ' '.join('%s %d' % (str(k).replace(' ', ''), table[k]) for k in sorted(table)))
print('t2: nu_ind < tau: %d; of them nu_ind = nu < tau: %d, nu_ind < nu = tau: %d' % (
    sum(r[2] < r[4] for r in rows), sum(r[2] == r[3] < r[4] for r in rows), sum(r[2] < r[3] == r[4] for r in rows)))
print('t2: Q (stored, F_2) < tau: %d; Q = nu_ind: %d of %d' % (sum(r[5] < r[4] for r in rows), sum(r[5] == r[2] for r in rows), len(rows)))
f053 = [r for r in rows if r[2] < r[3] == r[4]]
exc = [(0,1,4),(0,2,3),(0,4,1),(1,3,1),(2,4,0),(3,0,1)]
for i, r in enumerate(f053):
    if r[5] != r[2]: print('t2: F053 case %d has Q = %d = tau > nu_ind = %d; H = %s; is the round 628 exception: %s' % (i, r[5], r[2], r[0], sorted(r[0]) == exc))
print('t2: F053 cases with Q < tau = sr: %d of %d' % (sum(r[5] < r[4] for r in f053), len(f053)))

# ---------- t3: tightness by exact linear algebra ----------
def tight(H):
    # tight iff no two labels of one part are forced equal on the rational solution space of u_a + v_b + w_c = 0 (cells)
    idx = {}
    for e in H:
        for f in range(3): idx.setdefault((f, e[f]), len(idx))
    n = len(idx)
    rows_ = []
    for e in H:
        r = [Fraction(0)] * n
        for f in range(3): r[idx[(f, e[f])]] = Fraction(1)
        rows_.append(r)
    def rref(M):
        M = [r[:] for r in M]; piv = []; r = 0
        for c in range(n):
            p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
            if p is None: continue
            M[r], M[p] = M[p], M[r]; iv = 1 / M[r][c]; M[r] = [v * iv for v in M[r]]
            for i in range(len(M)):
                if i != r and M[i][c] != 0:
                    fct = M[i][c]; M[i] = [a - fct * b for a, b in zip(M[i], M[r])]
            piv.append(c); r += 1
        return M[:r], piv
    R, piv = rref(rows_)
    def in_rowspace(v):
        v = v[:]
        for row, c in zip(R, piv):
            if v[c] != 0:
                fct = v[c]; v = [a - fct * b for a, b in zip(v, row)]
        return all(a == 0 for a in v)
    for (f, i), a in idx.items():
        for (g, j), b in idx.items():
            if f == g and i < j:
                v = [Fraction(0)] * n; v[a] = 1; v[b] = -1
                if in_rowspace(v): return False
    return True
print('t3: tight: F052 %s, second example %s, round 628 exception %s, all %d sample supports %s; 629 (a) %s, 629 (b) %s (not claimed tight)' % (
    tight([(0,0,0),(1,1,1),(2,2,2),(1,0,2)]), tight([(0,0,0),(1,1,1),(2,2,2),(0,1,2)]), tight(exc), len(rows), all(tight(r[0]) for r in rows),
    tight([(0,0,0),(1,1,1),(0,0,1)]), tight([(0,0,0),(1,1,1),(0,0,1),(1,1,0)])))
v, vi = nu_and_nuind(exc)
box_ok = all(all(e[f] in {exc[j][f] for j in M} for f in range(3)) for M in matchings(exc) if len(M) == 3 for e in [(0,4,1)])
print('t3: exception: nu = %d, nu_ind = %d, tau = %d; every 3-matching has (0,4,1) in its box: %s; cells in rows a1, a3: %s' % (
    v, vi, tau(exc), box_ok, [e for e in exc if e[0] in (1, 3)]))

# ---------- t4: exhaustive decision of Q = n for n x n x n tensors over F_p (no SAT, no slice-space argument) ----------
def full_subrank(H, n, p):
    # Q(T) = n iff invertible A, B, C with (A x B x C) T = <n>. For a choice of the rows of A (up to scaling and
    # order) put S_i = sum_a A_ia T_a (matrices indexed b, c). Need rows b_j of B with b_j S_i = 0 (i != j) and the
    # vectors b_i S_i linearly independent (then B is invertible and C exists).
    pts = []
    for v in itertools.product(range(p), repeat=n):
        nz = [x for x in v if x]
        if nz and nz[0] == 1: pts.append(v)
    allv = [v for v in itertools.product(range(p), repeat=n) if any(v)]
    T = [[[0]*n for _ in range(n)] for _ in range(n)]
    for a, b, c in H: T[a][b][c] = 1
    def rank(M):
        M = [list(r) for r in M]; r = 0
        for c in range(len(M[0])):
            pv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
            if pv is None: continue
            M[r], M[pv] = M[pv], M[r]; iv = pow(M[r][c], p - 2, p)
            for i in range(r + 1, len(M)):
                fct = M[i][c] * iv % p
                if fct: M[i] = [(x - fct * y) % p for x, y in zip(M[i], M[r])]
            r += 1
        return r
    def lmul(b, S): return tuple(sum(b[j] * S[j][c] for j in range(n)) % p for c in range(n))
    found = 0; tried = 0
    for rowsA in itertools.combinations(pts, n):
        if rank(rowsA) < n: continue
        tried += 1
        S = [[[sum(rowsA[i][a] * T[a][b][c] for a in range(n)) % p for c in range(n)] for b in range(n)] for i in range(n)]
        cand = []
        for j in range(n):
            cj = set()
            for b in pts:
                if all(not any(lmul(b, S[i])) for i in range(n) if i != j):
                    w = lmul(b, S[j])
                    if any(w): cj.add(w)
            cand.append(cj)
        if all(cand) and any(rank(ch) == n for ch in itertools.product(*cand)): found += 1
    return found, tried
for name, H in [('e000+e111+e222+e102', [(0,0,0),(1,1,1),(2,2,2),(1,0,2)]), ('e000+e111+e222+e012', [(0,0,0),(1,1,1),(2,2,2),(0,1,2)]),
                ('control <3>', [(0,0,0),(1,1,1),(2,2,2)]), ('control e000+e111+e222+e001', [(0,0,0),(1,1,1),(2,2,2),(0,0,1)])]:
    res = []
    for p in (2, 3, 5, 7):
        fnd, tr = full_subrank(H, 3, p); res.append('F_%d: %d of %d' % (p, fnd, tr))
    print('t4: %-28s frames A admitting a restriction onto <3>: %s' % (name, '; '.join(res)))
for name, H in [('629 (a) e000+e111+e001', [(0,0,0),(1,1,1),(0,0,1)]), ('629 (b) e000+e111+e001+e110', [(0,0,0),(1,1,1),(0,0,1),(1,1,0)])]:
    res = []
    for p in (2, 3, 5, 7, 11):
        fnd, tr = full_subrank(H, 2, p); res.append('F_%d: %d of %d' % (p, fnd, tr))
    print('t4: %-28s frames A admitting a restriction onto <2>: %s' % (name, '; '.join(res)))

# ---------- t5: point counts of round 630 (C program) ----------
src = 'audits/scripts/audit_r630_pointcount_pass2.c'; exe = '/tmp/audit_r630_pc'
if subprocess.call(['gcc', '-O2', '-o', exe, src, '-lm']) == 0:
    inp = '%d\n' % len(f053)
    for (H, n, vi, v, t, Q) in f053:
        nc = max(e[2] for e in H) + 1
        inp += '%d %d %d %d %d ' % (n, n, nc, t, len(H)) + ' '.join('%d %d %d' % e for e in H) + '\n'
    out = subprocess.run([exe], input=inp, capture_output=True, text=True).stdout.strip().split('\n')
    stored = {}
    for l in open(D + 'r630_gr.txt'):
        m = re.match(r'case (\d+) .*p=7,11,13: ([\d.]+) ([\d.]+) ([\d.]+)', l)
        if m: stored[int(m[1])] = (m[2], m[3], m[4])
    agree = 0; lo = {3: 9, 4: 9}; hi = {3: 0, 4: 0}; below_Q = []; rmax = 0; rmin = 99; last = []
    for i, l in enumerate(out):
        vals = re.findall(r'p=(\d+) ([\d.]+) r=([\d.]+)', l)
        ar = {int(p): a for p, a, r in vals}; rr = {int(p): float(r) for p, a, r in vals}
        if (ar[7], ar[11], ar[13]) == stored[i]: agree += 1
        t = f053[i][4]; lo[t] = min(lo[t], float(ar[13])); hi[t] = max(hi[t], float(ar[13]))
        if float(ar[13]) < f053[i][5]: below_Q.append(i)
        rmax = max(rmax, rr[23]); rmin = min(rmin, rr[23]); last.append((rr[7], rr[13], rr[23]))
    print('t5: %d cases; AR values at p = 7, 11, 13 equal to the stored r630_gr.txt on %d' % (len(out), agree))
    print('t5: range at p = 13: tau = 3: [%.3f, %.3f], tau = 4: [%.3f, %.3f]' % (lo[3], hi[3], lo[4], hi[4]))
    print('t5: cases with AR_13 < Q (stored F_2 value):', below_Q)
    print('t5: ratio |V(F_p)| / p^(N - tau) at p = 23 lies in [%.3f, %.3f]; decreasing in p from 7 to 23 on %d of %d cases' % (
        rmin, rmax, sum(a >= b >= c for a, b, c in last), len(last)))
    print('t5: ratios (p = 7, 13, 23) of the first three cases and of the exception:', last[0], last[1], last[2], last[3])
