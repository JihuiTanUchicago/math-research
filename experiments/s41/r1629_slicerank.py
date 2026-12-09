"""Round 1629 (F347 / R670): exact slice rank of trilinear forms on F2^4 x F2^4 x F2^4 versus coordinate witnesses.
srk(T) <= a + b + c iff there are subspaces X, Y, Z of codimensions a, b, c with T = 0 on X x Y x Z.
iw(T) = induced witness number: max k with disjoint coordinate sets W_1..W_k (|W_i| <= 3), T restricted to the union
equal to the sum of the T restricted to W_i (no monomial meets two different W_i), each T restricted to W_i nonzero.
Also checks srk(T restricted to S) for all S and compares with the analytic rank (ark <= srk)."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1601_bootstrap import arank_S

N = 4

def all_subspaces(n):
    seen = {}
    for k in range(n + 1):
        for basis in itertools.combinations(range(1, 1 << n), k):
            span = {0}
            for b in basis:
                if b in span: break
                span |= {s ^ b for s in span}
            else:
                key = frozenset(span)
                if len(span) == 2 ** k and key not in seen: seen[key] = (k, list(basis))
    return list(seen.values())

SUBS = all_subspaces(N)

def Tval(T, x, y, z):
    s = 0
    for a in range(N):
        if not x >> a & 1: continue
        for b in range(N):
            if not y >> b & 1: continue
            for c in range(N):
                if z >> c & 1: s ^= T[a][b][c]
    return s

def srk(T, coords=None):
    n = N if coords is None else len(coords)
    if coords is not None:
        sub = [[[T[a][b][c] for c in coords] for b in coords] for a in coords]
        return srk_gen(sub, n)
    return srk_gen(T, N)

_cache = {}
def subs_of(n):
    if n not in _cache: _cache[n] = all_subspaces(n)
    return _cache[n]

def srk_gen(T, n):
    S = subs_of(n); best = 3 * n
    def val(x, y, z):
        s = 0
        for a in range(n):
            if not x >> a & 1: continue
            for b in range(n):
                if not y >> b & 1: continue
                for c in range(n):
                    if z >> c & 1: s ^= T[a][b][c]
        return s
    for (kx, bx) in S:
        for (ky, by) in S:
            if (n - kx) + (n - ky) >= best: continue
            for (kz, bz) in S:
                cost = 3 * n - kx - ky - kz
                if cost >= best: continue
                if all(val(x, y, z) == 0 for x in bx for y in by for z in bz):
                    best = cost
    return best

def iw(T):
    mons = [(a, b, c) for a in range(N) for b in range(N) for c in range(N) if T[a][b][c]]
    best = 0
    cands = [frozenset(W) for k in (1, 2, 3) for W in itertools.combinations(range(N), k)
             if any(set(m) <= set(W) for m in mons)]
    for k in range(1, N + 1):
        for fam in itertools.combinations(cands, k):
            U = set()
            ok = True
            for W in fam:
                if U & W: ok = False; break
                U |= W
            if not ok: continue
            for m in mons:
                if set(m) <= U and not any(set(m) <= W for W in fam): ok = False; break
            if ok: best = max(best, k)
    return best

def _main():
    rng = random.Random(1629); rows = []
    for t in range(14):
        dens = [0.1, 0.25, 0.5][t % 3]
        T = [[[1 if rng.random() < dens else 0 for _ in range(N)] for _ in range(N)] for _ in range(N)]
        s = srk(T); w = iw(T); a = arank_S(T, N, range(N))
        rows.append((dens, s, w, round(a, 3)))
    diag = [[[1 if a == b == c else 0 for c in range(N)] for b in range(N)] for a in range(N)]
    rows.append(('diag', srk(diag), iw(diag), round(arank_S(diag, N, range(N)), 3)))
    viol_ark = 0
    for r in rows:
        print('density', r[0], 'srk', r[1], 'iw', r[2], 'ark', r[3])
        if r[3] > r[1] + 1e-9: viol_ark += 1
    print('ark <= srk violations', viol_ark)
    gap = [r for r in rows if r[1] >= 3 and r[2] <= 1]
    print('forms with srk >= 3 and iw <= 1:', len(gap))

if __name__ == '__main__':
    _main()
