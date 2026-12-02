"""Round 577: lower bound for generic geometric rank via sub-supports. Since {GR <= r} is closed, generic GR on Z >= GR of any tensor
supported on Z' subset Z; by R107 this is VC(Z') when Z' is in the private-vertex/matching class. Compare
best(Z) = max over such Z' of VC(Z') with sc(Z) on random antichain supports."""
import itertools, random, sys
exec(open('r565_gr.py').read().split('\nrng = random')[0])
def in_class(Zp):
    deg = {}
    for c in Zp:
        for g in range(3): deg[(g, c[g])] = deg.get((g, c[g]), 0) + 1
    nonpriv = [c for c in Zp if all(deg[(g, c[g])] >= 2 for g in range(3))]
    # non-private edges must be pairwise disjoint in every coordinate
    for a, b in itertools.combinations(nonpriv, 2):
        if any(a[g] == b[g] for g in range(3)): return False
    return True
def vcZ(Zp):
    V = sorted({(g, c[g]) for c in Zp for g in range(3)})
    for k in range(len(V) + 1):
        for C in itertools.combinations(V, k):
            s = set(C)
            if all(any((g, c[g]) in s for g in range(3)) for c in Zp): return k
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); gaps = 0; st = {}
for _ in range(trials):
    P = []; order = list(itertools.product(range(n), repeat=3)); rng.shuffle(order)
    for c in order:
        if rng.random() < 0.7 and anti(P + [c]): P.append(c)
    Z = sorted(P)
    if len(Z) > 12: continue
    sc = cover(set(Z), n); best = 0
    for k in range(len(Z), 0, -1):
        if k < best: break
        for Zp in itertools.combinations(Z, k):
            if in_class(Zp):
                best = max(best, vcZ(Zp))
                if best == sc: break
        if best == sc: break
    st[(sc, best)] = st.get((sc, best), 0) + 1; gaps += best < sc
    if best < sc: print('GAP', Z, 'sc', sc, 'best', best, flush=True)
print(f'n={n}: (sc, best class sub-support VC) {sorted(st.items())}; gaps {gaps}')
