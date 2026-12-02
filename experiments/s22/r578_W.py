"""Round 578: class W = supports where, for some distinguished part g, every g-vertex c is private or has at most one edge without a
private coordinate in the other two parts. Coverage test: best(Z) = max VC(Z') over Z' subset Z in W, versus sc(Z)."""
import itertools, random, sys
exec(open('r577_sub.py').read().split('\nrng = random')[0])
def in_W(Zp):
    deg = {}
    for c in Zp:
        for g in range(3): deg[(g, c[g])] = deg.get((g, c[g]), 0) + 1
    for g in range(3):
        others = [h for h in range(3) if h != g]; ok = True
        byc = {}
        for c in Zp: byc.setdefault(c[g], []).append(c)
        for cv, es in byc.items():
            if deg[(g, cv)] == 1: continue
            bad = [e for e in es if all(deg[(h, e[h])] >= 2 for h in others)]
            if len(bad) > 1: ok = False; break
        if ok: return True
    return False
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); gaps = 0; st = {}
for _ in range(trials):
    P = []; order = list(itertools.product(range(n), repeat=3)); rng.shuffle(order)
    for c in order:
        if rng.random() < 0.7 and anti(P + [c]): P.append(c)
    Z = sorted(P)
    if len(Z) > 12: continue
    sc = cover(set(Z), n); best = 0
    for k in range(len(Z), 0, -1):
        for Zp in itertools.combinations(Z, k):
            if in_W(Zp):
                best = max(best, vcZ(Zp))
                if best == sc: break
        if best == sc: break
    st[(sc, best)] = st.get((sc, best), 0) + 1; gaps += best < sc
    if best < sc: print('GAP', Z, 'sc', sc, 'best', best, flush=True)
print(f'n={n}: (sc, best W sub-support VC) {sorted(st.items())}; gaps {gaps}')
