"""Round 1569: exact check of the dual-count form of EXP-MOMENT (m = 2).
E_(V_BC) P_(x,y)(x_a^T W_ad y_d = 0 all a,d)
  = E_(x,y) 2^(-m^2) #{Lambda in F2^(A x D) : p_bc^T Lambda q_bc = 0 for all bc in S},
p_bc[a] = G_L[a,b] x_(a,c) [ac in S], q_bc[d] = y_(d,b) [bd in S] G_R[c,d]."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1565_pivot import make, Wmat
rng = random.Random(15692)
bad = 0
for m in (2,):
    for _ in range(10):
        GL, GR, S, U, V = make(m, 0.7, 0.8, rng)
        BC = [(b, c) for b in range(m, 2 * m) for c in range(m) if S[(b, c)]]
        n = m * m
        A = list(range(m)); D = list(range(m, 2 * m))
        # left side
        lhs = 0.0
        for vb in range(1 << len(BC)):
            Vx = dict(V)
            for t, e in enumerate(BC):
                Vx[e] = bool(vb >> t & 1)
            cnt = 0
            for x in range(1 << n):
                for y in range(1 << n):
                    ok = True
                    for a in A:
                        for d in D:
                            if not S[(a, d)]:
                                continue
                            s = 0
                            for c in range(m):
                                if not (x >> (a * m + c) & 1) or not S[(a, c)] or not GR[(c, d)]:
                                    continue
                                for b in range(m, 2 * m):
                                    if (y >> ((d - m) * m + (b - m)) & 1) and S[(b, d)] and GL[(a, b)] and Vx[(b, c)]:
                                        s ^= 1
                            if s:
                                ok = False; break
                        if not ok:
                            break
                    cnt += ok
            lhs += cnt / 4 ** n
        lhs /= 2 ** len(BC)
        # right side (Lambda supported on live pairs ad in S)
        ADs = [(a, d) for a in A for d in D if S[(a, d)]]
        rhs = 0.0
        for x in range(1 << n):
            for y in range(1 << n):
                cnt = 0
                for lm in range(1 << len(ADs)):
                    ok = True
                    for (b, c) in BC:
                        s = 0
                        for t, (a, d) in enumerate(ADs):
                            if lm >> t & 1 and (x >> (a * m + c) & 1) and S[(a, c)] and GL[(a, b)] and (y >> ((d - m) * m + (b - m)) & 1) and S[(b, d)] and GR[(c, d)]:
                                s ^= 1
                        if s:
                            ok = False; break
                    cnt += ok
                rhs += cnt / 2 ** len(ADs)
        rhs /= 4 ** n
        if abs(lhs - rhs) > 1e-9:
            bad += 1; print('FAIL', m, lhs, rhs)
print('dual-count identity: failures', bad)
