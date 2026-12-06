"""Round 1140 (item 55): do NOT gates ever save size for small monotone functions? Exact SAT minimisation of
L_t (size with at most t NOT gates, NOT counted as a gate) for all monotone functions on 4 variables and for a sample of
classes on 5 variables, t in {0, 1}. Encoding as experiments/s34/r1127_slicemin.py plus a cardinality bound on NOT gates."""
import itertools, time, sys
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
def exists(n, tt, s, maxnot):
    R = len(tt); cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    val = {}; clauses = []; nots = []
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
        tAND, tOR, tNOT = new(), new(), new(); nots.append(tNOT)
        clauses += [[tAND, tOR, tNOT], [-tAND, -tOR], [-tAND, -tNOT], [-tOR, -tNOT]]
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
    if maxnot == 0: clauses += [[-x] for x in nots]
    else:
        enc = CardEnc.atmost(lits=nots, bound=maxnot, top_id=cnt[0], encoding=EncType.seqcounter); clauses += enc.clauses
    with Cadical153(bootstrap_with=clauses) as S: return S.solve()
def minsize(n, tt, maxnot, cap=12):
    if sum(tt) in (0, len(tt)): return 0
    for i in range(n):
        if all(tt[r] == ((r >> (n - 1 - i)) & 1) for r in range(2 ** n)): return 0
    for s in range(1, cap + 1):
        if exists(n, tt, s, maxnot): return s
    return None
def monotone_classes(n):
    pts = list(range(2 ** n)); seen = set(); reps = []
    # enumerate antichains via up-sets recursively (n <= 5): iterate over all functions for n = 4, sample for n = 5
    def is_mono(tt):
        for r in pts:
            if tt[r]:
                for i in range(n):
                    if not (r >> i) & 1 and not tt[r | (1 << i)]: return False
        return True
    def canon(tt):
        best = None
        for perm in itertools.permutations(range(n)):
            key = tuple(tt[sum(((r >> i) & 1) << perm[i] for i in range(n))] for r in pts)
            if best is None or key < best: best = key
        return best
    return is_mono, canon
def main():
    t0 = time.time()
    n = 4; is_mono, canon = monotone_classes(n); classes = {}
    for bits in range(2 ** 16):
        tt = [(bits >> r) & 1 for r in range(16)]
        if is_mono(tt):
            c = canon(tt); classes.setdefault(c, tt)
    gaps = []
    for c, tt in classes.items():
        l0 = minsize(n, tt, 0); l1 = minsize(n, tt, 1)
        gaps.append((l0, l1))
    print(f"n=4: monotone classes={len(classes)}; classes with L_1 < L_0: {sum(1 for a,b in gaps if a is not None and b is not None and b < a)}; max L_0={max(a for a,b in gaps)}; time {time.time()-t0:.0f}s", flush=True)
    # n = 5: random monotone functions from random antichains
    import random; random.seed(1140); n = 5; is_mono, canon = monotone_classes(n); done = {}; res = []
    while len(done) < 40 and time.time() - t0 < 420:
        anti = random.sample(range(32), random.randint(2, 6))
        tt = [1 if any((r & a) == a for a in anti) else 0 for r in range(32)]
        c = canon(tt)
        if c in done: continue
        l0 = minsize(n, tt, 0); l1 = minsize(n, tt, 1); done[c] = (l0, l1); res.append((l0, l1))
    print(f"n=5: sampled classes={len(done)}; with L_1 < L_0: {sum(1 for a,b in res if a is not None and b is not None and b < a)}; "
          f"unsolved={sum(1 for a,b in res if a is None or b is None)}; max L_0={max((a for a,b in res if a is not None), default=None)}; time {time.time()-t0:.0f}s", flush=True)
if __name__ == '__main__': main()
