"""Round 1637 (R678, F350): candidate intermediate notions for C1480.
im(T): largest induced diagonal: triples (a_i, b_i, c_i), i = 1..k, a's distinct, b's distinct, c's distinct, with
T[a_i][b_j][c_l] = 1 iff i = j = l (for i, j, l in [k]). srk(T) >= im(T) (restriction to the sub-box is a diagonal of
size k, slice rank of the k-diagonal is k, slice rank does not increase under coordinate restriction).
fr(T): minimum of the three flattening ranks (srk <= fr).
Checks at N = 4, 5 (all coordinate sets S) and N = 6 (full form): (a) im <= srk <= fr; (b) im(T_S) >= number of
diagonal triples of a maximum induced diagonal surviving in S (exact inheritance); (c) ratios im/srk and fr/srk."""
import random, itertools, math, sys
sys.path.insert(0, '.')
from r1632_srk5 import srk_fast, restrict, rand_form

def im_diag(T, n):
    mons = [(a, b, c) for a in range(n) for b in range(n) for c in range(n) if T[a][b][c]]
    best = [[]]
    def ok_add(cur, m):
        a, b, c = m
        if any(a == x[0] or b == x[1] or c == x[2] for x in cur): return False
        A = [x[0] for x in cur] + [a]; Bv = [x[1] for x in cur] + [b]; C = [x[2] for x in cur] + [c]
        k = len(A)
        for i in range(k):
            for j in range(k):
                for l in range(k):
                    if (i == k - 1 or j == k - 1 or l == k - 1):
                        want = 1 if i == j == l else 0
                        if T[A[i]][Bv[j]][C[l]] != want: return False
        return True
    def rec(start, cur):
        if len(cur) > len(best[0]): best[0] = list(cur)
        if len(cur) + (len(mons) - start) <= len(best[0]): return
        for i in range(start, len(mons)):
            if ok_add(cur, mons[i]):
                cur.append(mons[i]); rec(i + 1, cur); cur.pop()
    rec(0, [])
    return best[0]

def frank(T, n):
    best = n
    for mode in range(3):
        rows = []
        for a in range(n):
            v = 0
            for b in range(n):
                for c in range(n):
                    t = (T[a][b][c], T[b][a][c], T[b][c][a])[mode]
                    if t: v |= 1 << (b * n + c)
            rows.append(v)
        basis = []
        for v in rows:
            for bb in basis: v = min(v, v ^ bb)
            if v: basis.append(v)
        best = min(best, len(basis))
    return best

def _main():
    rng = random.Random(1637)
    badA = badB = 0; rows = []
    for n, cnt, allS in ((4, 16, True), (5, 16, True), (6, 6, False)):
        for t in range(cnt):
            d = [0.05, 0.12, 0.25, 0.5][t % 4]
            T = rand_form(n, d, rng)
            s = srk_fast(T, n)
            if s == 0: continue
            D = im_diag(T, n); k = len(D); f = frank(T, n)
            if not (k <= s <= f): badA += 1
            if allS:
                for kk in range(n + 1):
                    for S in itertools.combinations(range(n), kk):
                        surv = sum(1 for (a, b, c) in D if a in S and b in S and c in S)
                        if surv == 0: continue
                        TS = restrict(T, S)
                        if len(im_diag(TS, kk)) < surv: badB += 1
            rows.append((n, d, s, k, f))
    for r in rows: print('N', r[0], 'dens', r[1], 'srk', r[2], 'im', r[3], 'fr', r[4])
    print('(a) im <= srk <= fr failures', badA)
    print('(b) inheritance failures', badB)
    for n in (4, 5, 6):
        sel = [r for r in rows if r[0] == n]
        print('N', n, 'mean im/srk %.3f' % (sum(r[3] / r[2] for r in sel) / len(sel)), 'min im/srk %.3f' % min(r[3] / r[2] for r in sel),
              'dense (dens >= 0.25) mean im/srk %.3f' % (sum(r[3] / r[2] for r in sel if r[1] >= 0.25) / max(1, sum(1 for r in sel if r[1] >= 0.25))))

if __name__ == '__main__':
    _main()
