"""Round 1570: COLUMN-FACTORIZATION of the dual count (R613).

For fixed Lambda (on S_AD), y, G_L and the S-bits on B x D, the conditions for different c
involve disjoint randomness (G_R[c,.], S-bits on A x {c} and B x {c}) and x_(.,c), so
  P(Lambda) = E_(y, G_L, S_BD) phi(y)^m,  phi = E_(c-masks) 2^(-r_c),
  r_c = dim span{ v_bc : b, bc in S },  v_bc[a] = s_ac G_L[a,b] sum_d Lambda_ad y_(d,b) s_bd G_R[c,d].
(1) exact check for m = 2 against direct enumeration over x, y and all masks;
(2) Monte Carlo of -log2(phi)/m for random dense Lambda and for one-row Lambda, m = 4..10.
"""
import random, itertools, math, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big

def r_c(m, Lam, y, GL, sBD, GRc, sAc, sBc):
    vecs = []
    for b in range(m):
        if not sBc[b]:
            continue
        v = 0
        for a in range(m):
            if sAc[a] and GL[a][b]:
                t = 0
                for d in range(m):
                    t ^= Lam[a][d] & y[d][b] & sBD[b][d] & GRc[d]
                if t:
                    v |= 1 << a
        vecs.append(v)
    return rank_big(vecs)

def exact_m2(rng):
    m = 2; p = 0.6; q = 0.7
    bad = 0
    for _ in range(6):
        Lam = [[rng.random() < 0.6 for _ in range(m)] for _ in range(m)]
        GL = [[rng.random() < p for _ in range(m)] for _ in range(m)]
        sBD = [[rng.random() < q for _ in range(m)] for _ in range(m)]
        # direct: average over y, x, and c-masks (GR, sAC, sBC) with their probabilities
        def cm_iter():
            for bits in itertools.product((0, 1), repeat=3 * m):
                GRc = bits[:m]; sAc = bits[m:2 * m]; sBc = bits[2 * m:]
                w = 1.0
                for t in GRc: w *= p if t else 1 - p
                for t in sAc + sBc: w *= q if t else 1 - q
                yield w, GRc, sAc, sBc
        direct = 0.0; fact = 0.0
        for yb in range(1 << (m * m)):
            y = [[yb >> (d * m + b) & 1 for b in range(m)] for d in range(m)]
            phi = sum(w * 2.0 ** (-r_c(m, Lam, y, GL, sBD, GRc, sAc, sBc)) for w, GRc, sAc, sBc in cm_iter())
            fact += phi ** m
            # direct: all columns c independently with masks, and x uniform
            tot = 0.0
            for masks in itertools.product(list(cm_iter()), repeat=m):
                w = 1.0
                for mm in masks: w *= mm[0]
                cnt = 0
                for xb in range(1 << (m * m)):
                    ok = True
                    for c in range(m):
                        _, GRc, sAc, sBc = masks[c]
                        for b in range(m):
                            if not sBc[b]:
                                continue
                            s = 0
                            for a in range(m):
                                for d in range(m):
                                    s ^= (xb >> (a * m + c) & 1) & sAc[a] & GL[a][b] & Lam[a][d] & y[d][b] & sBD[b][d] & GRc[d]
                            if s:
                                ok = False
                    cnt += ok
                tot += w * cnt / 2 ** (m * m)
            direct += tot
        direct /= 2 ** (m * m); fact /= 2 ** (m * m)
        if abs(direct - fact) > 1e-9:
            bad += 1; print('FAIL', direct, fact)
    print('column factorization exact check (m = 2, 6 instances): failures', bad)

if __name__ == '__main__':
    rng = random.Random(1570)
    exact_m2(rng)
    for p, q in ((0.5, 0.5), (0.7, 0.8)):
        for m in (4, 6, 8, 10):
            for kind in ('dense', 'one-row'):
                vals = []
                for _ in range(8):
                    if kind == 'dense':
                        Lam = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
                    else:
                        Lam = [[(a == 0 and rng.random() < 0.5) for _ in range(m)] for a in range(m)]
                    y = [[rng.random() < 0.5 for _ in range(m)] for _ in range(m)]
                    GL = [[rng.random() < p for _ in range(m)] for _ in range(m)]
                    sBD = [[rng.random() < q for _ in range(m)] for _ in range(m)]
                    T = 400
                    phi = 0.0
                    for _ in range(T):
                        GRc = [rng.random() < p for _ in range(m)]
                        sAc = [rng.random() < q for _ in range(m)]
                        sBc = [rng.random() < q for _ in range(m)]
                        phi += 2.0 ** (-r_c(m, Lam, y, GL, sBD, GRc, sAc, sBc))
                    phi /= T
                    vals.append(-math.log2(phi) / m)
                print('p=%.1f q=%.1f m=%2d %-7s -log2(phi)/m: min %.3f mean %.3f' % (p, q, m, kind, min(vals), sum(vals) / len(vals)))
                sys.stdout.flush()
