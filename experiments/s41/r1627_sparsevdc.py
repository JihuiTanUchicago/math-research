"""Round 1627 (R668): exact check of SPARSE-VDC (R574) in degrees D = 3, 4, 5, every inequality of the chain:
  |bias_p P|^(2^(D-2))  (=a)  <=  E_S |bias_unif P_S|^(2^(D-2))  (=b)            [COUPLING + Jensen]
                           <=  E_S E_(h_1..h_(D-2)) |bias_unif D_h1..D_h(D-2) P_S| (=c)   [van der Corput tower]
                           <=  E_S E_h 2^(-rank M[S,S]/2)  (=d), and |bias Q| in {0, 2^(-rank/2)} for quadratic Q.
Also the COUPLING identity bias_p P = E_S bias_unif P_S (exact). Random polynomials of degree <= D on N <= 6 or 7
coordinates (monomial lists), p in {1/2, 1/4, 1/8} (q = 2p), full enumeration over S, h and y."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1594_apexfactor import rank2

def evalP(mons, y):
    s = 0
    for mo in mons:
        if mo & y == mo: s ^= 1
    return s

def bias_p(mons, N, p):
    tot = 0.0
    for x in range(1 << N):
        w = bin(x).count('1')
        tot += (p ** w) * ((1 - p) ** (N - w)) * (-1) ** evalP(mons, x)
    return tot

def table_on(mons, Sbits):
    # function on F2^S embedded: y ranges over subsets of S
    S = [i for i in range(32) if Sbits >> i & 1]
    vals = {}
    for sub in range(1 << len(S)):
        y = 0
        for t, i in enumerate(S):
            if sub >> t & 1: y |= 1 << i
        vals[y] = evalP(mons, y)
    return S, vals

def bias_tab(vals):
    return sum((-1) ** v for v in vals.values()) / len(vals)

def deriv(vals, h):
    return {y: vals[y] ^ vals[y ^ h] for y in vals}

def rank_quad(vals, S):
    rows = []
    for a in S:
        r = 0
        for t, b in enumerate(S):
            if a != b:
                ea, eb = 1 << a, 1 << b
                r |= (vals[ea | eb] ^ vals[ea] ^ vals[eb] ^ vals[0]) << t
        rows.append(r)
    return rank2(rows, len(S))

def subsets(Sbits):
    S = [i for i in range(32) if Sbits >> i & 1]
    out = []
    for sub in range(1 << len(S)):
        y = 0
        for t, i in enumerate(S):
            if sub >> t & 1: y |= 1 << i
        out.append(y)
    return out

def chain(mons, N, D, p):
    q = 2 * p; k = D - 2
    a = abs(bias_p(mons, N, p)) ** (2 ** k)
    b = c = d = 0.0; ident = 0.0; quad_bad = 0
    for Sb in range(1 << N):
        w = bin(Sb).count('1'); pS = (q ** w) * ((1 - q) ** (N - w))
        S, vals = table_on(mons, Sb)
        bu = bias_tab(vals); ident += pS * bu
        b += pS * abs(bu) ** (2 ** k)
        hs = subsets(Sb); cs = ds = 0.0; cnt = 0
        for H in itertools.product(hs, repeat=k):
            Q = vals
            for h in H: Q = deriv(Q, h)
            bq = abs(bias_tab(Q)); r = rank_quad(Q, S)
            if not (abs(bq) < 1e-12 or abs(bq - 2 ** (-r / 2)) < 1e-12): quad_bad += 1
            cs += bq; ds += 2 ** (-r / 2); cnt += 1
        c += pS * cs / cnt; d += pS * ds / cnt
    return a, b, c, d, abs(ident - bias_p(mons, N, p)), quad_bad

def _main():
    rng = random.Random(1627); viol = 0; idfail = 0; qbad = 0; n = 0; ratios = []
    for D, N, trials in ((3, 6, 12), (4, 6, 8), (5, 5, 6)):
        for _ in range(trials):
            mons = set()
            for _ in range(rng.randint(2, 8)):
                deg = rng.randint(1, D); mons.add(sum(1 << i for i in rng.sample(range(N), deg)))
            mons.add(sum(1 << i for i in rng.sample(range(N), D)))
            for p in (0.5, 0.25, 0.125):
                a, b, c, d, idf, qb = chain(list(mons), N, D, p)
                n += 1; idfail += idf > 1e-12; qbad += qb
                for x, y in ((a, b), (b, c), (c, d)):
                    if x > y + 1e-12: viol += 1
                ratios.append(a / d if d > 0 else 0)
    print('cases', n, '; chain violations', viol, '; coupling identity failures', idfail, '; quadratic bias form failures', qbad)
    print('max ratio a/d', round(max(ratios), 4), 'mean', round(sum(ratios) / len(ratios), 4))

if __name__ == '__main__':
    _main()
