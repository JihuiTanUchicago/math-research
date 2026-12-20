#!/usr/bin/env python3
"""Audit run 329, pass 2 of rounds 699 to 707 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md.
Needs /tmp/a329/fullp (audit_r704_r707_fullp_pass2.c) and /tmp/a329/full_f2 (audit_r674_r684_full_pass2.c).
  b1        19 census supports of d = 3 (experiments/s22/r694_d3.txt): no full restriction over F_2, F_3, F_5
            (exhaustion over B, fullp); F_2 also with full_f2
  b2        cross-check fullp against full_f2 on random 6-cell supports (d = 3, F_2), yes and no cases
  b3 [k n]  312 census supports of d = 4 (r705_d4.txt): no full restriction over F_2 (full_f2), part k of n
  b4        d = 3, F_11, F_13: the census supports with min(nb, nc) = 3
  b5 [nb lim] d = 4 census over F_3 (fullp): supports with min(nb, nc) = nb, first lim of them
  b6        positive control of fullp over F_3, F_5, F_7: supports with a monomial full restriction
  a1        R150 on supports: random (B, C) on random supports with D_r in span{M_p}; (a) by brute force over
            A + ker Psi against (b), (c), (d); Lemma K'
  a2        run-174 criterion (single-entry codimension-one hard case) on supports: brute force over GL_r x GL_r
"""
import ast, itertools, random, subprocess, sys, time
ROOT = __file__.rsplit('/audits/', 1)[0]
def load(f): return [ast.literal_eval(l) for l in open(ROOT + '/experiments/s22/' + f) if l.startswith('[(')]
def norm(Z, swap=None):
    bs = sorted({x[1] for x in Z}); cs = sorted({x[2] for x in Z}); as_ = sorted({x[0] for x in Z})
    Z = [(as_.index(a), bs.index(b), cs.index(c)) for a, b, c in Z]
    nb, nc = len(bs), len(cs)
    if swap is None: swap = nb > nc
    if swap: Z = [(a, c, b) for a, b, c in Z]; nb, nc = nc, nb
    return Z, len(as_), nb, nc
def rec(Z, d, nb, nc, pre): return '%s %d %d %d %d ' % (pre, d, nb, nc, len(Z)) + ' '.join('%d %d %d' % x for x in Z) + '\n'
def run(prog, inp): return subprocess.run(['/tmp/a329/' + prog], input=inp, capture_output=True, text=True).stdout.split()

def b1():
    S = load('r694_d3.txt'); print('supports', len(S))
    for p in (2, 3, 5, 7):
        t = time.time(); out = run('fullp', ''.join(rec(*norm(Z), str(p)) for Z in S))
        print('fullp p = %d: supports with a full restriction: %d of %d (%.0f s)' % (p, sum(o != '0' for o in out), len(out), time.time() - t), flush=True)
    out = run('full_f2', ''.join(rec(*norm(Z), '0') for Z in S)); print('full_f2: full', out.count('1'), 'of', len(out))
def b2(N=3000):
    rng = random.Random(329); yes = no = bad = 0; inp1 = inp2 = ''
    for _ in range(N):
        nb = rng.randint(2, 4); nc = rng.randint(2, 4); Z = set()
        for a in range(3):
            while sum(1 for x in Z if x[0] == a) < rng.choice((1, 2, 2, 3)): Z.add((a, rng.randrange(nb), rng.randrange(nc)))
        Zn, d, nb, nc = norm(sorted(Z), swap=False)
        inp1 += rec(Zn, d, nb, nc, '2'); inp2 += rec(Zn, d, nb, nc, '0')
    o1 = run('fullp', inp1); o2 = run('full_f2', inp2)
    for x, y in zip(o1, o2):
        if (x != '0') != (y == '1'): bad += 1
        elif y == '1': yes += 1
        else: no += 1
    print('b2: random d = 3 supports %d, full %d, not full %d, disagreements %d' % (N, yes, no, bad))
def b3(k=0, n=1):
    S = load('r705_d4.txt')[k::n]; t = time.time()
    out = run('full_f2', ''.join(rec(*norm(Z), '0') for Z in S))
    print('b3 part %d of %d: supports %d, with a full restriction over F_2: %d, refused %d (%.0f s)' % (k, n, len(out), out.count('1'), out.count('-1'), time.time() - t))
def b4():
    S = [Z for Z in load('r694_d3.txt') if norm(Z)[2] == 3]
    for p in (11, 13):
        t = time.time(); out = run('fullp', ''.join(rec(*norm(Z), str(p)) for Z in S))
        print('b4 p = %d, min(nb, nc) = 3: full %d of %d (%.0f s)' % (p, sum(o != '0' for o in out), len(out), time.time() - t), flush=True)
def b5(nbsel=4, lim=1000):
    S = [Z for Z in load('r705_d4.txt') if norm(Z)[2] == nbsel][:lim]; t = time.time()
    out = run('fullp', ''.join(rec(*norm(Z), '3') for Z in S))
    print('b5 d = 4, p = 3, min(nb, nc) = %d: full %d of %d (%.0f s)' % (nbsel, sum(o != '0' for o in out), len(out), time.time() - t))
def b6(N=40):
    rng = random.Random(6)
    for p, d in ((3, 3), (5, 3), (7, 3), (3, 4)):
        inp = ''
        for _ in range(N if p < 7 else 6):
            Z = {(i, i, i) for i in range(d)}
            for _ in range(d):
                a = rng.randrange(d); b = rng.randrange(d + 1); c = rng.randrange(d + 1)
                if b == d or c == d: Z.add((a, b, c))
            perm = list(range(d + 1)); rng.shuffle(perm); perm2 = list(range(d + 1)); rng.shuffle(perm2)
            inp += rec(*norm(sorted((a, perm[b], perm2[c]) for a, b, c in Z), swap=False), str(p))
        out = run('fullp', inp); print('b6 control p = %d d = %d: supports with a monomial full restriction %d, found full %d' % (p, d, len(out), sum(o != '0' for o in out)), flush=True)
# ---------- part A: linear algebra mod p ----------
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
def solve(Ms, target, p):   # x with sum_q x_q Ms[q] = target ; (particular, kernel basis) or (None, None)
    d = len(Ms); aug = [[Ms[q][e] for q in range(d)] + [target[e]] for e in range(len(target))]
    R, piv = rref(aug, d + 1, p)
    if d in piv: return None, None
    x = [0] * d
    for r, pc in enumerate(piv): x[pc] = R[r][d]
    ker = []
    for c in range(d):
        if c in piv: continue
        v = [0] * d; v[c] = 1
        for r, pc in enumerate(piv): v[pc] = (-R[r][c]) % p
        ker.append(v)
    return x, ker
def slices(Z, d, B, C, r, p):   # M_q = B T_q C^T flattened
    Ms = [[0] * (r * r) for _ in range(d)]
    for a, b, c in Z:
        for j in range(r):
            if B[j][b]:
                for k in range(r): Ms[a][j * r + k] = (Ms[a][j * r + k] + B[j][b] * C[k][c]) % p
    return Ms
def E(r, i, j): return [int((a, b) == (i, j)) for a in range(r) for b in range(r)]
def rand_support(rng, d):
    nb = rng.randint(2, 4); nc = rng.randint(2, 4); Z = set()
    for a in range(d):
        while sum(1 for x in Z if x[0] == a) < rng.choice((1, 1, 2, 2, 3)): Z.add((a, rng.randrange(nb), rng.randrange(nc)))
    return sorted(Z), nb, nc
def apply_check(Z, d, A, B, C, r, p):   # (A x B x C) T_Z == <r> ?
    for i in range(r):
        for j in range(r):
            for k in range(r):
                s = sum(A[i][a] * B[j][b] * C[k][c] for a, b, c in Z) % p
                if s != int(i == j == k): return False
    return True
def sample(rng, p, r, d):
    while True:
        Z, nb, nc = rand_support(rng, d)
        if r == 2:
            B = [[rng.randrange(p) for _ in range(nb)] for _ in range(r)]; C = [[rng.randrange(p) for _ in range(nc)] for _ in range(r)]
        else:
            # r = 3: plant.  Three cells with distinct a, b, c values get unit columns; the other columns are random.
            # (Rejection from uniform B, C accepts about 1 sample in 10^4.)  The planted cells need not form an
            # induced matching, and the other columns are arbitrary, so non-monomial restrictions do occur.
            cells = rng.sample(Z, 3) if len(Z) >= 3 else []
            if len({x[0] for x in cells}) < 3 or len({x[1] for x in cells}) < 3 or len({x[2] for x in cells}) < 3: continue
            B = [[rng.randrange(p) if rng.random() < 0.5 else 0 for _ in range(nb)] for _ in range(r)]
            C = [[rng.randrange(p) if rng.random() < 0.5 else 0 for _ in range(nc)] for _ in range(r)]
            for i, (a, b, c) in enumerate(cells):
                for j in range(r): B[j][b] = int(i == j); C[j][c] = int(i == j)
        Ms = slices(Z, d, B, C, r, p); sols = [solve(Ms, E(r, i, i), p) for i in range(r)]
        if any(s[0] is None for s in sols): continue
        return Z, B, C, Ms, sols
def a1(N=1500, cap=45):
    for p, r, d in ((2, 2, 3), (2, 2, 4), (2, 2, 5), (2, 3, 4), (2, 3, 5), (3, 2, 3), (3, 2, 4), (3, 3, 4), (5, 2, 3)):
        rng = random.Random(1000 * p + 10 * r + d); st = dict(n=0, nozero=0, a=0, mism=0, struct=0, diag=0, Kprime_fail=0, hard=0)
        t0 = time.time()
        while st['n'] < N and time.time() - t0 < cap:      # time cap: rejection sampling is slow for r = 3
            Z, B, C, Ms, sols = sample(rng, p, r, d); ker = sols[0][1]
            # a random valid A, resampled a few times to favour 'no zero column'
            for _ in range(6):
                A = [[(s[0][q] + sum(c * kv[q] for c, kv in zip(co, ker))) % p for q in range(d)] for s, co in zip(sols, [[rng.randrange(p) for _ in ker] for _ in sols])]
                if all(any(A[i][q] for i in range(r)) for q in range(d)): break
            assert apply_check(Z, d, A, B, C, r, p)
            st['n'] += 1; zc = any(not any(A[i][q] for i in range(r)) for q in range(d)); st['nozero'] += not zc
            # (a) brute force: some column q can be cleared in all rows simultaneously by ker Psi
            kerels = [[sum(c * kv[q] for c, kv in zip(co, ker)) % p for q in range(d)] for co in itertools.product(range(p), repeat=len(ker))]
            a_true = any(all(any((A[i][q] + ke[q]) % p == 0 for ke in kerels) for i in range(r)) for q in range(d))
            m = {(j, k): [Ms[q][j * r + k] for q in range(d)] for j in range(r) for k in range(r)}
            S = list(m.values()); W = [m[j, k] for j in range(r) for k in range(r) if j != k]
            dS = rank(S, d, p); dW = rank(W, d, p)
            okstruct = all(all(sum(A[i][q] * v[q] for q in range(d)) % p == int(j == k == i) for i in range(r)) for (j, k), v in m.items()) and dS == r + dW
            st['struct'] += not okstruct
            bcond = zc or dS < d; ccond = zc or rank(Ms, r * r, p) < d; dcond = zc or dW != d - r
            if not (a_true == bcond == ccond == dcond): st['mism'] += 1
            st['a'] += a_true; st['hard'] += (not zc and not a_true)
            if dW == 0:
                st['diag'] += 1
                if not a_true: st['Kprime_fail'] += 1
        print('a1 p=%d r=%d d=%d:' % (p, r, d), st, flush=True)
def GL(r, p):
    return [M for M in ([list(e[i * r:(i + 1) * r]) for i in range(r)] for e in itertools.product(range(p), repeat=r * r)) if rank(M, r, p) == r]
def mm(G, B, p): return [[sum(G[i][j] * B[j][c] for j in range(len(B))) % p for c in range(len(B[0]))] for i in range(len(G))]
def a2():
    for p, r, target in ((2, 2, 300), (3, 2, 150), (5, 2, 25), (2, 3, 60)):
        d = r + 1; rng = random.Random(77 * p + r); G_ = GL(r, p); st = dict(hard1=0, cols=0, reach=0, mism=0, cases_reach=0, multi=0, valid_GH=0); tries = 0; t0 = time.time()
        while st['hard1'] < target and time.time() - t0 < 150:
            tries += 1; Z, B, C, Ms, sols = sample(rng, p, r, d)
            if rank(Ms, r * r, p) < d: continue           # S != F^d : not the hard case
            A = [s[0] for s in sols]                      # unique
            if any(not any(A[i][q] for i in range(r)) for q in range(d)): continue
            m = {(j, k): [Ms[q][j * r + k] for q in range(d)] for j in range(r) for k in range(r)}
            off = [(j, k) for j in range(r) for k in range(r) if j != k and any(m[j, k])]
            if len(off) != 1: st['multi'] += 1; continue
            j, k = off[0]; kap = m[j, k]; st['hard1'] += 1
            crit = [rank([m[j, j], m[k, k], kap, [int(q == pp) for q in range(d)]], d, p) == 3 and rank([m[j, j], m[k, k], [int(q == pp) for q in range(d)]], d, p) == 3 for pp in range(d)]
            brute = [False] * d
            for G in G_:
                GB = mm(G, B, p)
                for H in G_:
                    HC = mm(H, C, p); Ms2 = slices(Z, d, GB, HC, r, p); s2 = [solve(Ms2, E(r, i, i), p) for i in range(r)]
                    if any(s[0] is None for s in s2): continue      # (G B, H C) is not the (B, C)-part of a restriction
                    assert not any(s[1] for s in s2); st['valid_GH'] += 1
                    A2 = [s[0] for s in s2]
                    for pp in range(d):
                        if not any(A2[i][pp] for i in range(r)):
                            if not brute[pp]: assert apply_check(Z, d, A2, GB, HC, r, p)
                            brute[pp] = True
            st['cols'] += d; st['reach'] += sum(brute); st['mism'] += sum(x != y for x, y in zip(crit, brute)); st['cases_reach'] += any(brute)
        print('a2 p=%d r=%d:' % (p, r), st, 'samples', tries, flush=True)
if __name__ == '__main__':
    t = sys.argv[1]
    if t in ('b3', 'b5'): globals()[t](*(int(x) for x in sys.argv[2:4]))
    else: globals()[t]()
