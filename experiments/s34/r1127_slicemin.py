"""Round 1127 (item 52): exact minimum circuit size of slice functions, monotone {AND2, OR2} versus general
{AND2, OR2, NOT} (NOT counted as a gate), by SAT (pysat CaDiCaL). A k-slice function on n variables is 0 below
weight k, 1 above weight k, arbitrary on weight k."""
import itertools, sys, random, time
from pysat.solvers import Cadical153
def exists(n, tt, s, mono):
    R = len(tt); cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    val = {}; clauses = []
    def V(node, r):
        if node < n: return 'T' if (r >> (n - 1 - node)) & 1 else 'F'
        return val[(node, r)]
    for g in range(n, n + s):
        for r in range(R): val[(g, r)] = new()
    def lit_eq(x, node, r):
        v = V(node, r)
        if v == 'T': return [[x]]
        if v == 'F': return [[-x]]
        return [[-x, v], [x, -v]]
    for g in range(n, n + s):
        tAND, tOR, tNOT = new(), new(), new()
        clauses += [[tAND, tOR, tNOT], [-tAND, -tOR], [-tAND, -tNOT], [-tOR, -tNOT]]
        if mono: clauses.append([-tNOT])
        preds = list(range(g)); sa = [new() for _ in preds]; sb = [new() for _ in preds]
        clauses.append(sa[:]); clauses.append(sb[:])
        for i in range(len(preds)):
            for j in range(i + 1, len(preds)): clauses += [[-sa[i], -sa[j]], [-sb[i], -sb[j]]]
        for i in range(len(preds)):
            for j in range(i + 1): clauses.append([-sa[i], -sb[j], tNOT])
        for r in range(R):
            va, vb, vg = new(), new(), val[(g, r)]
            for i, p in enumerate(preds):
                for c in lit_eq(va, p, r): clauses.append([-sa[i]] + c)
                for c in lit_eq(vb, p, r): clauses.append([-sb[i]] + c)
            clauses += [[-tAND, -vg, va], [-tAND, -vg, vb], [-tAND, vg, -va, -vb]]
            clauses += [[-tOR, vg, -va], [-tOR, vg, -vb], [-tOR, -vg, va, vb]]
            clauses += [[-tNOT, vg, va], [-tNOT, -vg, -va]]
    out = n + s - 1
    for r in range(R): clauses.append([val[(out, r)]] if tt[r] else [-val[(out, r)]])
    with Cadical153(bootstrap_with=clauses) as S: return S.solve()
def minsize(n, tt, mono, cap=14):
    for i in range(n):  # projection
        if all(tt[r] == ((r >> (n - 1 - i)) & 1) for r in range(2 ** n)): return 0
    for s in range(1, cap + 1):
        if exists(n, tt, s, mono): return s
    return None
def slice_tt(n, k, bits):
    pts = [r for r in range(2 ** n) if bin(r).count('1') == k]
    tt = [1 if bin(r).count('1') > k else 0 for r in range(2 ** n)]
    for p, b in zip(pts, bits): tt[p] = b
    return tt, len(pts)
def canon(n, k, bits):
    pts = [r for r in range(2 ** n) if bin(r).count('1') == k]
    S = frozenset(p for p, b in zip(pts, bits) if b); best = None
    for perm in itertools.permutations(range(n)):
        def pm(r): return sum(((r >> (n - 1 - i)) & 1) << (n - 1 - perm[i]) for i in range(n))
        key = tuple(sorted(pm(p) for p in S))
        if best is None or key < best: best = key
    return best
def main():
    t0 = time.time(); rows = []
    for (n, k, sample) in [(4, 2, None), (5, 2, 40)]:
        npts = len([r for r in range(2 ** n) if bin(r).count('1') == k])
        allbits = list(itertools.product((0, 1), repeat=npts))
        if sample: random.seed(n * 100 + k); allbits = random.sample(allbits, 400)
        seen = {}; 
        for b in allbits:
            c = canon(n, k, b)
            if c not in seen: seen[c] = b
            if sample and len(seen) >= sample: break
        gaps = []; maxgap = (-1, None)
        for c, b in seen.items():
            tt, _ = slice_tt(n, k, b)
            g = minsize(n, tt, False); m = minsize(n, tt, True)
            gaps.append((m, g))
            if m is not None and g is not None and m - g > maxgap[0]: maxgap = (m - g, b, m, g)
        nm = sum(1 for m, g in gaps if m is not None and g is not None)
        print(f"n={n} k={k}: classes tested={len(seen)} solved={nm} max(L_mon - L)={maxgap[0]} at L_mon={maxgap[2]} L={maxgap[3]}; "
              f"mean L_mon={sum(m for m,g in gaps if m is not None)/max(1,nm):.2f} mean L={sum(g for m,g in gaps if g is not None)/max(1,nm):.2f}; "
              f"classes with L_mon > L: {sum(1 for m,g in gaps if m is not None and g is not None and m>g)}; time {time.time()-t0:.0f}s", flush=True)
if __name__ == '__main__': main()
