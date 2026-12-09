"""Round 1653 (R694): end-to-end exact check at K_5 (N = 10, k = 2) for non-classical phases F = e(C/2 + Q/4 + L/8).
adv = abs(E_null F - E_K E_planted F)/2 <= (abs(E_null F) + E_K abs(E_K-planted F))/2 and
  abs(E_null F)^8 <= E_S bias(T_F on S) <= bias(T_F)^(alpha^3),
  abs(E_planted,K F)^8 <= E_S bias(T_F on S - E(K)), E_K of it <= (E_K bias(T_F on U_K))^(alpha^3),
alpha = log2(1/(1 - q/6)), q = 2p. Bias of T_F on a set S by a Gray-code count over (h, g) in F2^S x F2^S."""
import itertools, math, cmath, random, sys
sys.path.insert(0, '.')
from r1652_mixed import phase, Tf

def bias_on(T, S):
    S = list(S); s = len(S)
    if s == 0: return 1.0
    outmask = sum(1 << c for c in S)
    col = {}
    for a in S:
        for b in S:
            v = 0
            for c in S:
                if T[(a, b, c)]: v |= 1 << c
            col[(a, b)] = v
    cnt = 0
    for hm in range(1 << s):
        hs = [S[i] for i in range(s) if hm >> i & 1]
        cols = []
        for b in S:
            v = 0
            for a in hs: v ^= col[(a, b)]
            cols.append(v)
        cur = 0; cnt += 1
        prev = 0
        for i in range(1, 1 << s):
            gray = i ^ (i >> 1); bit = (gray ^ prev).bit_length() - 1; prev = gray
            cur ^= cols[bit]
            if cur == 0: cnt += 1
    return cnt / 4 ** s

def _main():
    rng = random.Random(1653); n = 5; E = list(itertools.combinations(range(n), 2)); N = len(E)
    Ks = [set(E.index(e) for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), 2)]
    full = list(range(N)); out = []; bad = 0
    tri = set(tuple(sorted((E.index((a, b)), E.index((a, c)), E.index((b, c))))) for a, b, c in itertools.combinations(range(n), 3))
    P2 = {(i, j): 1 for i in range(N) for j in range(i + 1, N) if set(E[i]) & set(E[j])}
    cases = [('Q/4 + L/8 (paths2, weight)', set(), P2, [1] * N),
             ('C/2 + Q/4 (triangles, paths2)', tri, P2, [0] * N),
             ('random Q/4 + L/8', set(), {p: rng.randrange(4) for p in itertools.combinations(range(N), 2)}, [rng.randrange(8) for _ in range(N)]),
             ('random C/2 + Q/4', set(m for m in itertools.combinations(range(N), 3) if rng.random() < 0.15), {p: rng.randrange(4) for p in itertools.combinations(range(N), 2)}, [0] * N)]
    for name, C, Q, L in cases:
        T = Tf(C, Q, L, N)
        sb = {}
        for s in range(N + 1):
            for S in itertools.combinations(full, s): sb[S] = bias_on(T, S)
        bT = sb[tuple(full)]
        F = [phase(C, Q, L, x, N) for x in range(1 << N)]
        bUK = sum(sb[tuple(i for i in full if i not in KE)] for KE in Ks) / len(Ks)
        for p in (0.25, 0.5):
            q = 2 * p; al3 = (-math.log2(1 - q / 6)) ** 3
            w = lambda x: p ** bin(x).count('1') * (1 - p) ** (N - bin(x).count('1'))
            En = sum(F[x] * w(x) for x in range(1 << N))
            ESn = sum(q ** len(S) * (1 - q) ** (N - len(S)) * v for S, v in sb.items())
            chk = [abs(En) ** 8 <= ESn + 1e-12, ESn <= bT ** al3 + 1e-12]
            Epl = 0; Eabs = 0.0; ESp = 0.0
            for KE in Ks:
                kmask = sum(1 << i for i in KE)
                e = sum(F[x] * p ** (bin(x).count('1') - len(KE)) * (1 - p) ** (N - bin(x).count('1')) for x in range(1 << N) if x & kmask == kmask)
                Epl += e / len(Ks); Eabs += abs(e) / len(Ks)
                U = [i for i in full if i not in KE]
                es = sum(q ** s * (1 - q) ** (len(U) - s) * sb[S] for s in range(len(U) + 1) for S in itertools.combinations(U, s))
                chk.append(abs(e) ** 8 <= es + 1e-12); ESp += es / len(Ks)
            chk.append(ESp <= bUK ** al3 + 1e-12)
            adv = abs(En - Epl) / 2; bound = (ESn ** 0.125 + ESp ** 0.125) / 2
            chk.append(adv <= bound + 1e-12)
            if not all(chk): bad += 1
            out.append((name, p, round(adv, 4), round(bound, 4), round(-math.log2(bT), 2)))
    for r in out: print('%-30s p %.2f adv %.4f chain bound %.4f arank(T_F) %.2f' % r)
    print('chain failures', bad, 'of', len(out))

if __name__ == '__main__':
    _main()
