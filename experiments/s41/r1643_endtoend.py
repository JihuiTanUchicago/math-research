"""Round 1643 (R684): end-to-end exact check of the cubic chain on the edge variables of K_5 (N = 10), k = 2.
Null: edges Bernoulli(p). Planted: a uniform 2-set K, its edge set to 1, other edges Bernoulli(p).
adv(P) = abs(E_null (-1)^P - E_planted (-1)^P)/2 <= (abs(bias_null) + E_K abs(bias_K))/2, and
  abs(bias_null)^4 <= E_S 2^(-arank_S(T)) <= bias(T)^(alpha^3)                          (R623 (i), R679)
  abs(bias_K)^4 <= E_S 2^(-arank_(S - E(K))(T)),  E_K of it <= (E_K bias(T; U_K^3))^(alpha^3) (R623 (i), R682 (i))
with q = 2p, alpha = log2(1/(1 - q/6)). Every quantity by full enumeration."""
import itertools, math, random, sys
sys.path.insert(0, '.')
from r1641_planted import edges, tform_from, bias_U

def val(mons, x):
    v = 0
    for m in mons:
        if all(x >> i & 1 for i in m): v ^= 1
    return v

def _main():
    rng = random.Random(1643); n = 5; k = 2
    E = edges(n); N = len(E); eid = {e: i for i, e in enumerate(E)}
    tri = [tuple(sorted((eid[(a, b)], eid[(a, c)], eid[(b, c)]))) for a, b, c in itertools.combinations(range(n), 3)]
    cubics = [('triangles', tri, [])]
    for t in range(3):
        cubics.append(('random %d' % t, [m for m in itertools.combinations(range(N), 3) if rng.random() < 0.08],
                       [m for kk in (1, 2) for m in itertools.combinations(range(N), kk) if rng.random() < 0.2]))
    Ks = list(itertools.combinations(range(n), k)); bad = 0; out = []
    for name, mons, low in cubics:
        T = tform_from(mons, N); full = list(range(N))
        sb = {}
        for s in range(N + 1):
            for S in itertools.combinations(full, s): sb[S] = bias_U(T, N, list(S)) if s else 1.0
        bT = sb[tuple(full)]
        EKs = [set(eid[e] for e in itertools.combinations(K, 2)) for K in Ks]
        bUK = sum(sb[tuple(i for i in full if i not in S)] for S in EKs) / len(Ks)
        for p in (0.2, 0.35, 0.5):
            q = 2 * p; al3 = (-math.log2(1 - q / 6)) ** 3
            def bias_with(fixed):
                tot = 0.0
                free = [i for i in full if i not in fixed]
                for xm in range(1 << len(free)):
                    x = 0; w = 1.0
                    for j, i in enumerate(free):
                        if xm >> j & 1: x |= 1 << i; w *= p
                        else: w *= 1 - p
                    for i in fixed: x |= 1 << i
                    tot += w * (-1) ** val(mons + low, x)
                return tot
            bn = bias_with(set()); bks = [bias_with(S) for S in EKs]
            adv = abs(bn - sum(bks) / len(Ks)) / 2
            ESn = sum(q ** len(S) * (1 - q) ** (N - len(S)) * v for S, v in sb.items())
            chk = [abs(bn) ** 4 <= ESn + 1e-12, ESn <= bT ** al3 + 1e-12]
            ESp = 0.0
            for S0, Kset in zip(EKs, Ks):
                U = [i for i in full if i not in S0]; e = 0.0
                for s in range(len(U) + 1):
                    for S in itertools.combinations(U, s):
                        e += q ** s * (1 - q) ** (len(U) - s) * sb[S]
                ESp += e / len(Ks)
                chk.append(abs(bks[Ks.index(Kset)]) ** 4 <= e + 1e-12)
            chk.append(ESp <= bUK ** al3 + 1e-12)
            bound = (ESn ** 0.25 + ESp ** 0.25) / 2
            chk.append(adv <= bound + 1e-12)
            if not all(chk): bad += 1
            out.append((name, p, round(adv, 4), round(bound, 4), round(-math.log2(bT), 2)))
    for r in out: print(r[0], 'p', r[1], 'adv', r[2], 'chain bound', r[3], 'arank', r[4])
    print('chain failures', bad, 'of', len(out))

if __name__ == '__main__':
    _main()
