# Round 676: Cauchy-Binet structure in full restrictions. With A invertible, D[p][i] = sum_{x in group p} b_x(i) c_x(i)
# is invertible; det D = sum over selections S (one cell per a-value) of det[w_x]_{x in S}, w_x = b_x o c_x.
# Test (F2): is every selection with det != 0 an induced matching?
import sys, random, itertools, time
import numpy as np
from collections import Counter
import r663_claw as R
from r676_model import Q_format_model
from r666_lin import tight_lp
def det2(M):
    M = [row[:] for row in M]; n = len(M)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c]), None)
        if p is None: return 0
        M[c], M[p] = M[p], M[c]
        for r in range(c + 1, n):
            if M[r][c]: M[r] = [(x + y) % 2 for x, y in zip(M[r], M[c])]
    return 1
def induced(S, H):
    for f in range(3):
        if len({x[f] for x in S}) < len(S): return False
    vals = [{x[f] for x in S} for f in range(3)]
    return not any(y not in S and all(y[f] in vals[f] for f in range(3)) for y in H)
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter(); bad = []
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 7); m = rng.randint(4, min(13, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, d = R.relabel(H)
        if not tight_lp(H): continue
        out = Q_format_model(H)
        if out is None: continue
        Hp, Bm, Cm = out           # Hp: cells with the smallest factor first
        r = len(Bm)
        groups = [[x for x in Hp if x[0] == p] for p in range(r)]
        w = {x: [Bm[i][x[1]] * Cm[i][x[2]] for i in range(r)] for x in Hp}
        nz = 0; nbad = 0; ngood = 0
        for S in itertools.product(*groups):
            if det2([w[x] for x in S]):
                nz += 1; ok = induced(list(S), Hp); st[('det!=0 selection induced', ok)] += 1
                nbad += (not ok); ngood += ok
                if not ok and len(bad) < 3: bad.append((Hp, S)); print('BAD', Hp, S, flush=True)
        st['full supports'] += 1
        if nbad: st[('support with bad selections: #bad parity', nbad % 2, '#good>0', ngood > 0)] += 1
    print('STATS', dict(st))
