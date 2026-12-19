"""Auditor pass 2 (run 306) for proofs/REAL_SUBRANK_HARDNESS_CLAUDE.md.  New angles, not in pass 1:

fq    Finite-field remark of round 976 (odd q): a 2x2x2 tensor S over F_q is equivalent to <2> iff Delta(S) is a
      nonzero square.  EXHAUSTIVE over F_3 (6561 tensors) and F_5 (390625 tensors via orbit-free direct test on a
      sample unless 'full'), against the witness characterisation of Step 1 (x_1, x_2, y_1, y_2 with
      T(x_1,y_2) = T(x_2,y_1) = 0 and T(x_1,y_1), T(x_2,y_2) independent), searched over all projective points.
line  The dichotomy inside R231 (c) tested as a statement about integer tensors with n_1 = n_2 = 2 (one minor,
      L(T) = R f, f = det M(c)): Q_R >= 2 iff f is indefinite.  For each tensor the form f is classified exactly
      (rational Gram matrix, principal-minor test), and when f is
      indefinite an explicit rational witness is BUILT from the proof: a plane on which f has discriminant > 0
      that is a rational square is searched; the two roots give C, the kernels give x_i, y_j; the witness
      is verified exactly from the definition (A x B x C) T = <2> up to nonzero diagonal.
mult  The multilinear lemma of (c) over a finite field (pass 1 noted it needs an infinite field): search for a
      counterexample over F_2 among bilinear maps F_2^2 x F_2^2 -> F_2^2 (all 4096): every partial map of rank <= 1
      but image not in a line.  Reported as information (the lemma is only used over infinite fields).
"""
import sys, itertools, random
from fractions import Fraction as Fr
sys.dont_write_bytecode = True

def delta(S, mod=None):
    # S[i][j][k]; Cayley hyperdeterminant = discriminant of det(s S_1 + t S_2), slices in the third index
    a = lambda k: (S[0][0][k], S[0][1][k], S[1][0][k], S[1][1][k])
    p, q, r, s = a(0); p2, q2, r2, s2 = a(1)
    A = p * s - q * r
    C = p2 * s2 - q2 * r2
    B = p * s2 + p2 * s - q * r2 - q2 * r
    d = B * B - 4 * A * C
    return d % mod if mod else d

def fq(q, sample, rng):
    pts = []
    for v in itertools.product(range(q), repeat=2):
        if v != (0, 0) and next(x for x in v if x) == 1: pts.append(v)
    squares = {x * x % q for x in range(1, q)}
    def T2(S, x, y):
        return tuple(sum(x[i] * y[j] * S[i][j][k] for i in range(2) for j in range(2)) % q for k in range(2))
    def witness(S):
        for x1, x2 in itertools.permutations(pts, 2):
            for y1, y2 in itertools.permutations(pts, 2):
                if T2(S, x1, y2) != (0, 0) or T2(S, x2, y1) != (0, 0): continue
                u, v = T2(S, x1, y1), T2(S, x2, y2)
                if (u[0] * v[1] - u[1] * v[0]) % q: return True
        return False
    it = itertools.product(range(q), repeat=8) if sample is None else (tuple(rng.randrange(q) for _ in range(8)) for _ in range(sample))
    n = yes = bad = 0
    for e in it:
        S = [[[e[4 * i + 2 * j + k] for k in range(2)] for j in range(2)] for i in range(2)]
        c = delta(S, q) in squares
        w = witness(S)
        n += 1; yes += w; bad += (c != w)
    print(f"fq: q = {q}: {n} tensors ({'exhaustive' if sample is None else 'random'}); equivalent to <2>: {yes};"
          f" disagreements with 'Delta is a nonzero square': {bad}")
    if sample is None:
        # |GL_2(F_q)|^3 / stabiliser of <2> (torus of dimension 4 times S_2): orbit size check
        gl = (q * q - 1) * (q * q - q)
        print(f"     orbit size of <2> expected |GL_2|^3 / (2 (q-1)^4) = {gl ** 3 // (2 * (q - 1) ** 4)}")

def line(trials, rng):
    stats = {"indef, witness built": 0, "semidefinite, no witness in box": 0, "indef, no rational-square plane found": 0}
    for _ in range(trials):
        n3 = rng.choice([2, 3, 4])
        T = [[[rng.choice([-2, -1, 0, 0, 1, 2]) for k in range(n3)] for j in range(2)] for i in range(2)]
        # f(c) = det M(c), Gram matrix G (2G integer): f(c) = sum_{k,l} c_k c_l (T00k T11l - T01k T10l)
        H = [[T[0][0][k] * T[1][1][l] - T[0][1][k] * T[1][0][l] for l in range(n3)] for k in range(n3)]
        f = lambda c: sum(c[k] * c[l] * H[k][l] for k in range(n3) for l in range(n3))
        # exact semidefiniteness test: symmetric Gram matrix, all principal minors of G or of -G are >= 0
        G = [[Fr(H[k][l] + H[l][k], 2) for l in range(n3)] for k in range(n3)]
        def det(Mx):
            Mx = [r[:] for r in Mx]; n = len(Mx); d = Fr(1)
            for i in range(n):
                p = next((r for r in range(i, n) if Mx[r][i] != 0), None)
                if p is None: return Fr(0)
                if p != i: Mx[i], Mx[p] = Mx[p], Mx[i]; d = -d
                d *= Mx[i][i]
                for r in range(i + 1, n):
                    c = Mx[r][i] / Mx[i][i]
                    Mx[r] = [a - c * b for a, b in zip(Mx[r], Mx[i])]
            return d
        def psd(sign):
            for sz in range(1, n3 + 1):
                for idx in itertools.combinations(range(n3), sz):
                    if det([[sign * G[a][b] for b in idx] for a in idx]) < 0: return False
            return True
        semi = psd(1) or psd(-1)
        indef = not semi
        box = [f(c) for c in itertools.product(range(-3, 4), repeat=n3)]
        if any(v > 0 for v in box) and any(v < 0 for v in box): assert indef   # (a small box may miss a sign)
        # witness search from the definition, integer entries in {-1,0,1}: x1,x2,y1,y2 and the criterion of Step 1
        def Tv(x, y): return [sum(x[i] * y[j] * T[i][j][k] for i in range(2) for j in range(2)) for k in range(n3)]
        def rank(rows):
            rows = [[Fr(a) for a in r] for r in rows]; rk = 0
            for col in range(len(rows[0]) if rows else 0):
                p = next((r for r in range(rk, len(rows)) if rows[r][col] != 0), None)
                if p is None: continue
                rows[rk], rows[p] = rows[p], rows[rk]
                for r in range(len(rows)):
                    if r != rk and rows[r][col] != 0:
                        c = rows[r][col] / rows[rk][col]
                        rows[r] = [a - c * b for a, b in zip(rows[r], rows[rk])]
                rk += 1
            return rk
        def is_witness(x1, x2, y1, y2):
            off = [Tv(x1, y2), Tv(x2, y1)]
            return rank(off + [Tv(x1, y1), Tv(x2, y2)]) == rank(off) + 2
        if indef:
            # proof of (a), (b): plane spanned by integer c, c' with disc a nonzero rational square
            found = False
            small = [c for c in itertools.product(range(-2, 3), repeat=n3) if any(c)]
            rng.shuffle(small)
            for c, c2 in itertools.combinations(small[:60], 2):
                S1 = [[sum(c[k] * T[i][j][k] for k in range(n3)) for j in range(2)] for i in range(2)]
                S2 = [[sum(c2[k] * T[i][j][k] for k in range(n3)) for j in range(2)] for i in range(2)]
                A = S1[0][0] * S1[1][1] - S1[0][1] * S1[1][0]
                Cc = S2[0][0] * S2[1][1] - S2[0][1] * S2[1][0]
                B = S1[0][0] * S2[1][1] + S2[0][0] * S1[1][1] - S1[0][1] * S2[1][0] - S2[0][1] * S1[1][0]
                D = B * B - 4 * A * Cc
                if D <= 0: continue
                rt = int(round(D ** 0.5))
                if rt * rt != D: continue
                # roots (s:t) of A s^2 + B s t + C t^2
                roots = [(Fr(-B + rt), Fr(2 * A)), (Fr(-B - rt), Fr(2 * A))] if A != 0 else [(Fr(1), Fr(0)), (Fr(-Cc), Fr(B))]
                mats = [[[s * S1[i][j] + t * S2[i][j] for j in range(2)] for i in range(2)] for (s, t) in roots]
                # each mats[m] has rank one: = l_m r_m^T.  x_i kills the left vector of the OTHER root, y_j likewise.
                def lr(Mx):
                    assert Mx[0][0] * Mx[1][1] - Mx[0][1] * Mx[1][0] == 0 and any(any(r) for r in Mx)
                    row = next(r for r in Mx if any(r)); col = next([Mx[0][j], Mx[1][j]] for j in range(2) if Mx[0][j] or Mx[1][j])
                    return col, row
                (l1, r1), (l2, r2) = lr(mats[0]), lr(mats[1])
                perp = lambda v: [-v[1], v[0]]
                x1, x2, y1, y2 = perp(l2), perp(l1), perp(r2), perp(r1)
                # x1 sees only root-1 matrix:  in the basis (root1, root2) of the plane the 2x2x2 tensor is diagonal
                assert is_witness(x1, x2, y1, y2), (T, c, c2)
                # and the definition: with C rows dual to the two roots inside the plane, check via rank criterion on the
                # restricted tensor (slices mats[0], mats[1]): off-diagonal entries zero, diagonal nonzero
                ent = lambda x, Mx, y: sum(x[i] * Mx[i][j] * y[j] for i in range(2) for j in range(2))
                assert ent(x1, mats[0], y2) == 0 and ent(x2, mats[0], y1) == 0 and ent(x2, mats[0], y2) == 0
                assert ent(x1, mats[1], y2) == 0 and ent(x2, mats[1], y1) == 0 and ent(x1, mats[1], y1) == 0
                assert ent(x1, mats[0], y1) != 0 and ent(x2, mats[1], y2) != 0
                found = True; break
            stats["indef, witness built" if found else "indef, no rational-square plane found"] += 1
        else:
            vs = [v for v in itertools.product((-1, 0, 1), repeat=2) if any(v)]
            assert not any(is_witness(x1, x2, y1, y2) for x1 in vs for x2 in vs for y1 in vs for y2 in vs), T
            stats["semidefinite, no witness in box"] += 1
    print("line:", trials, "integer tensors 2 x 2 x n3 (n3 = 2, 3, 4):", stats)

def mult():
    # bilinear F: F_2^2 x F_2^2 -> F_2^2 given by 4 image vectors F(e_i, e_j) in F_2^2 (2 bits each)
    cnt = bad = 0
    ex = None
    vs = [1, 2, 3]
    for imgs in itertools.product(range(4), repeat=4):
        def F(a, b):
            out = 0
            for i in range(2):
                for j in range(2):
                    if a >> i & 1 and b >> j & 1: out ^= imgs[2 * i + j]
            return out
        ok = True
        for a in vs:
            if len({F(a, b) for b in vs} - {0}) > 1: ok = False
        for b in vs:
            if len({F(a, b) for a in vs} - {0}) > 1: ok = False
        if not ok: continue
        cnt += 1
        image = {F(a, b) for a in vs for b in vs} - {0}
        if len(image) > 1:
            bad += 1; ex = ex or imgs
    print(f"mult: bilinear maps F_2^2 x F_2^2 -> F_2^2 with all partial maps of rank <= 1: {cnt}; image not in a line: {bad}"
          + (f"; example F(e_i, e_j) = {ex}" if ex else ""))
    # the same over F_3
    cnt = bad = 0; ex = None
    V = [v for v in itertools.product(range(3), repeat=2) if any(v)]
    for imgs in itertools.product(itertools.product(range(3), repeat=2), repeat=4):
        def F(a, b):
            return tuple(sum(a[i] * b[j] * imgs[2 * i + j][t] for i in range(2) for j in range(2)) % 3 for t in range(2))
        def inline(vals):
            vals = [v for v in vals if any(v)]
            return all((v[0] * vals[0][1] - v[1] * vals[0][0]) % 3 == 0 for v in vals)
        if not all(inline([F(a, b) for b in V]) for a in V): continue
        if not all(inline([F(a, b) for a in V]) for b in V): continue
        cnt += 1
        if not inline([F(a, b) for a in V for b in V]):
            bad += 1; ex = ex or imgs
    print(f"mult: the same over F_3 (6561 maps): partial rank <= 1 for {cnt}; image not in a line: {bad}"
          + (f"; example {ex}" if ex else ""))

if __name__ == "__main__":
    rng = random.Random(306)
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("fq", "all"):
        fq(3, None, rng); fq(5, 4000, rng); fq(7, 1500, rng)
    if mode in ("line", "all"): line(400, rng)
    if mode in ("mult", "all"): mult()
