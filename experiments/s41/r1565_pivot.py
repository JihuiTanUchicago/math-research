"""Round 1565: per-block behaviour of the matching pivot of R607 (C1443).

F rows (a,c) -> index a*m + c, columns (b,d) -> index d*m + (b-m) (block (a,d)).
Along a matching (a_j, d_j) we form the Schur complement block S_j (rows of a_j,
columns of d_j) and record r_j = rank S_j and mu_j = min(rank S_j, rank(S_j + W_j)),
where W_j is the U[a_j,d_j]-toggle of R607. Two matchings: the identity matching,
and a live matching (pairs with ad in S and (U,V)[a,d] != (0,0) first).
Also: exact check that flipping U[a_j,d_j] changes S_j by W_j only (m = 3, 4).
"""
import random, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big

def make(m, p, q, rng):
    GL = {(a, b): rng.random() < p for a in range(m) for b in range(m, 2 * m)}
    GR = {(c, d): rng.random() < p for c in range(m) for d in range(m, 2 * m)}
    S = {(x, y): rng.random() < q for x in range(2 * m) for y in range(2 * m)}
    U = {e: S[e] and rng.random() < 0.5 for e in S}
    V = {e: S[e] and rng.random() < 0.5 for e in S}
    return GL, GR, S, U, V

def Fmat(m, GL, GR, S, U, V):
    rows = []
    for a in range(m):
        for c in range(m):
            x = 0
            if S[(a, c)]:
                for d in range(m, 2 * m):
                    if not GR[(c, d)]:
                        continue
                    for b in range(m, 2 * m):
                        if S[(b, d)] and GL[(a, b)] and ((U[(a, d)] and V[(b, c)]) != (V[(a, d)] and U[(b, c)])):
                            x |= 1 << ((d - m) * m + (b - m))
            rows.append(x)
    return rows

def Wmat(m, GL, GR, S, V, a, d):
    rows = []
    for c in range(m):
        x = 0
        if S[(a, c)] and GR[(c, d)]:
            for b in range(m, 2 * m):
                if S[(b, d)] and GL[(a, b)] and V[(b, c)]:
                    x |= 1 << ((d - m) * m + (b - m))
        rows.append(x)
    return rows

def pivot_run(m, rows, order, Wfun):
    rows = list(rows)
    alive_r = set(range(m * m)); alive_c = set(range(m * m))
    out = []
    for (a, d) in order:
        Rj = [a * m + c for c in range(m)]
        cmask = sum(1 << ((d - m) * m + i) for i in range(m))
        Sj = [rows[r] & cmask for r in Rj]
        W = Wfun(a, d)
        r1 = rank_big(Sj); r2 = rank_big([x ^ w for x, w in zip(Sj, W)])
        out.append((r1, min(r1, r2), rank_big(W)))
        # eliminate within block
        cols_left = [(d - m) * m + i for i in range(m)]
        for r in Rj:
            piv = None
            for col in cols_left:
                if col in alive_c and rows[r] >> col & 1:
                    piv = col; break
            if piv is None:
                continue
            for r2_ in alive_r:
                if r2_ != r and rows[r2_] >> piv & 1:
                    rows[r2_] ^= rows[r]
            alive_r.discard(r); alive_c.discard(piv)
            for rr in alive_r:
                rows[rr] &= ~(1 << piv)
    return out

def check_toggle(rng):
    bad = 0; n = 0
    for m in (3, 4):
        for _ in range(10):
            GL, GR, S, U, V = make(m, 0.6, 0.7, rng)
            order = [(i, m + i) for i in range(m)]
            base = pivot_run(m, Fmat(m, GL, GR, S, U, V), order, lambda a, d: Wmat(m, GL, GR, S, V, a, d))
            for j, (a, d) in enumerate(order):
                if not S[(a, d)]:
                    continue
                U2 = dict(U); U2[(a, d)] = not U[(a, d)]
                alt = pivot_run(m, Fmat(m, GL, GR, S, U2, V), order, lambda a_, d_: Wmat(m, GL, GR, S, V, a_, d_))
                n += 1
                # rank of S_j with toggled bit must be one of the two recorded values
                r1, mu, _ = base[j]
                if alt[j][0] not in (r1,) and min(alt[j][0], r1) != mu:
                    bad += 1
                # earlier blocks unaffected
                if alt[:j] != base[:j]:
                    bad += 1
    print('toggle check: %d toggles, failures %d' % (n, bad))

if __name__ == '__main__':
    rng = random.Random(1565)
    check_toggle(rng)
    for m in (6, 8):
        T = 60 if m == 6 else 30
        for kind in ('identity', 'live'):
            fail = [0] * m; zero = [0] * m; tot = [0] * m; rsum = [0] * m
            for _ in range(T):
                GL, GR, S, U, V = make(m, 0.5, 0.5, rng)
                pairs = [(a, d) for a in range(m) for d in range(m, 2 * m)]
                if kind == 'identity':
                    order = [(i, m + i) for i in range(m)]
                else:
                    live = lambda a, d: S[(a, d)] and (U[(a, d)] or V[(a, d)])
                    used_a, used_d, order = set(), set(), []
                    for (a, d) in sorted(pairs, key=lambda e: (not live(*e), rng.random())):
                        if a not in used_a and d not in used_d:
                            order.append((a, d)); used_a.add(a); used_d.add(d)
                    order.sort(key=lambda e: not live(*e))
                out = pivot_run(m, Fmat(m, GL, GR, S, U, V), order, lambda a, d: Wmat(m, GL, GR, S, V, a, d))
                for j, (r, mu, w) in enumerate(out):
                    tot[j] += 1; rsum[j] += r
                    if mu < max(1, m // 8):
                        fail[j] += 1
                    if r == 0:
                        zero[j] += 1
            print('m=%d %-8s P(min-rank < %d) by j: %s | P(r_j = 0): %s | mean r_j: %s' % (
                m, kind, max(1, m // 8), ' '.join('%.2f' % (f / t) for f, t in zip(fail, tot)),
                ' '.join('%.2f' % (z / t) for z, t in zip(zero, tot)), ' '.join('%.1f' % (s / t) for s, t in zip(rsum, tot))))
            sys.stdout.flush()
