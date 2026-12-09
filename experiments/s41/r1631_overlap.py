"""Round 1631 (R672): exact test of C1480 at N = 4 and of two witness notions.
For random trilinear forms T on F2^4 (and the diagonal form):
  srk(T) and srk(T restricted to S) for all 16 coordinate sets S (exhaustive, srk_gen of r1629);
  E_q 2^(-srk(T_S)) for S q-random, q in {1/2, 1/3}, exactly (weights q^|S| (1-q)^(4-|S|));
  chat(q) = -log2 E_q 2^(-srk(T_S)) / (q^3 srk(T)): C1480 asks chat bounded below by a constant;
  nw(T): non-induced witnesses = max number of pairwise disjoint coordinate sets of size <= 3 each carrying a monomial;
  K(T): number of rank-certifying configurations = nonsingular r x r minors of the x-flattening (r = its rank),
        compared with 2^srk(T).
Exact small-case checks of the two identities used in Section 496:
  (A) srk(T) <= srk(T_S) + 3 (N - |S|) for every S (peeling the slices of the deleted coordinates);
  (B) srk(T) <= min flattening rank."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1629_slicerank import srk_gen

N = 4

def restrict(T, S):
    return [[[T[a][b][c] for c in S] for b in S] for a in S]

def srk_S(T, S):
    S = list(S)
    if not S: return 0
    sub = restrict(T, S)
    if not any(sub[a][b][c] for a in range(len(S)) for b in range(len(S)) for c in range(len(S))): return 0
    return srk_gen(sub, len(S))

def rank_rows(rows):
    rows = [r for r in rows]; rk = 0
    for bit in range(64):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i] >> bit & 1: piv = i; break
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i] >> bit & 1: rows[i] ^= rows[rk]
        rk += 1
    return rk

def flat_rows(T, mode):
    rows = []
    for a in range(N):
        v = 0
        for b in range(N):
            for c in range(N):
                t = (T[a][b][c], T[b][a][c], T[b][c][a])[mode]
                if t: v |= 1 << (b * N + c)
        rows.append(v)
    return rows

def K_count(T):
    rows = flat_rows(T, 0); r = rank_rows(rows); cnt = 0
    for R in itertools.combinations(range(N), r):
        for C in itertools.combinations(range(N * N), r):
            sub = []
            for i in R:
                v = 0
                for k, col in enumerate(C):
                    if rows[i] >> col & 1: v |= 1 << k
                sub.append(v)
            if rank_rows(sub) == r: cnt += 1
    return r, cnt

def nw(T):
    mons = [(a, b, c) for a in range(N) for b in range(N) for c in range(N) if T[a][b][c]]
    cands = [frozenset(m) for m in mons]
    best = 0
    for k in range(1, N + 1):
        for fam in itertools.combinations(set(cands), k):
            if sum(len(W) for W in fam) == len(frozenset().union(*fam)): best = max(best, k)
    return best

def _main():
    rng = random.Random(1631)
    forms = []
    for t in range(24):
        dens = [0.08, 0.15, 0.3, 0.5][t % 4]
        forms.append((dens, [[[1 if rng.random() < dens else 0 for _ in range(N)] for _ in range(N)] for _ in range(N)]))
    forms.append(('diag', [[[1 if a == b == c else 0 for c in range(N)] for b in range(N)] for a in range(N)]))
    badA = badB = 0; worst = {0.5: 9e9, 1 / 3: 9e9}; rows = []
    for dens, T in forms:
        s = srk_S(T, range(N))
        if s == 0: continue
        sr = {S: srk_S(T, S) for k in range(N + 1) for S in itertools.combinations(range(N), k)}
        for S, v in sr.items():
            if s > v + 3 * (N - len(S)): badA += 1
        fr = min(rank_rows(flat_rows(T, m)) for m in range(3))
        if s > fr: badB += 1
        ch = {}
        for q in (0.5, 1 / 3):
            E = sum(q ** len(S) * (1 - q) ** (N - len(S)) * 2.0 ** (-v) for S, v in sr.items())
            import math
            ch[q] = -math.log2(E) / (q ** 3 * s); worst[q] = min(worst[q], ch[q])
        r, K = K_count(T)
        rows.append((dens, s, nw(T), r, K, round(ch[0.5], 3), round(ch[1 / 3], 3)))
    for x in rows: print('dens', x[0], 'srk', x[1], 'nw', x[2], 'flatrank', x[3], 'K', x[4], 'chat(1/2)', x[5], 'chat(1/3)', x[6])
    print('identity A failures', badA, 'identity B failures', badB)
    print('min chat: q=1/2 %.3f, q=1/3 %.3f' % (worst[0.5], worst[1 / 3]))
    print('nw >= srk/2 in', sum(1 for x in rows if 2 * x[2] >= x[1]), 'of', len(rows))
    print('K >= 2^srk in', sum(1 for x in rows if x[4] >= 2 ** x[1]), 'of', len(rows))

if __name__ == '__main__':
    _main()
