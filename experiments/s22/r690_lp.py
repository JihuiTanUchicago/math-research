# Round 690: torus-degeneration shrink step for Lemma F. Given a full restriction (B, C) (F2), find a constant-sum
# labelling L (L_a + L_b + L_c = K on cells) and sigma in supp(D) with coverers x_p (B[sp, b(x_p)] = C[sp, c(x_p)] = 1)
# such that b(x_p), c(x_p) minimise L on the supports of rows sigma(p) of B and C (then E(L) = 0 and the t -> 0 limit
# is a full restriction supported on the row minima), with L non-constant on some row support (strict shrink).
# Iterate until monomial. Report success / stuck.
import sys, random, time, itertools
from collections import Counter
import numpy as np
from scipy.optimize import linprog
import r663_claw as R
from r666_lin import tight_lp
from r676_model import Q_format_model
from r689_moves import analyse
def perms_in_support(D, d):
    D = np.array(D) % 2
    def rec(p, used):
        if p == d: yield []; return
        for i in range(d):
            if i not in used and D[p][i]:
                for rest in rec(p + 1, used | {i}): yield [i] + rest
    yield from rec(0, set())
def shrink(H, B, C, d):
    D, canc = analyse(H, B, C, d)
    vals = [('a', v) for v in sorted({x[0] for x in H})] + [('b', v) for v in sorted({x[1] for x in H})] + [('c', v) for v in sorted({x[2] for x in H})]
    ix = {v: k for k, v in enumerate(vals)}; nv = len(vals) + 1  # last variable = K
    Aeq = []
    for x in H:
        row = np.zeros(nv); row[ix[('a', x[0])]] = 1; row[ix[('b', x[1])]] = 1; row[ix[('c', x[2])]] = 1; row[-1] = -1; Aeq.append(row)
    groups = [[x for x in H if x[0] == p] for p in range(d)]
    for sig in itertools.islice(perms_in_support(D, d), 200):
        cov = [[x for x in groups[p] if B[sig[p], x[1]] and C[sig[p], x[2]]] for p in range(d)]
        if any(not c for c in cov): continue
        for xs in itertools.islice(itertools.product(*cov), 200):
            Aub = []; obj = np.zeros(nv)
            for p, x in enumerate(xs):
                i = sig[p]
                for v in np.nonzero(B[i])[0]:
                    if v != x[1]:
                        row = np.zeros(nv); row[ix[('b', x[1])]] = 1; row[ix[('b', v)]] = -1; Aub.append(row); obj -= -row  # maximise L_v - L_b(x)
                for w in np.nonzero(C[i])[0]:
                    if w != x[2]:
                        row = np.zeros(nv); row[ix[('c', x[2])]] = 1; row[ix[('c', w)]] = -1; Aub.append(row); obj -= -row
            if not Aub: continue
            res = linprog(-obj, A_ub=np.array(Aub), b_ub=np.zeros(len(Aub)), A_eq=np.array(Aeq), b_eq=np.zeros(len(Aeq)), bounds=[(-1, 1)] * nv, method='highs')
            if res.status == 0 and -res.fun > 1e-7:
                L = res.x; B2, C2 = B.copy(), C.copy()
                for p, x in enumerate(xs):
                    i = sig[p]
                    mb = min(L[ix[('b', v)]] for v in np.nonzero(B[i])[0]); mc = min(L[ix[('c', w)]] for w in np.nonzero(C[i])[0])
                    for v in np.nonzero(B[i])[0]:
                        if L[ix[('b', v)]] > mb + 1e-9: B2[i, v] = 0
                    for w in np.nonzero(C[i])[0]:
                        if L[ix[('c', w)]] > mc + 1e-9: C2[i, w] = 0
                return B2, C2
    return None
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 6); m = rng.randint(4, min(12, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        f = min(range(3), key=lambda k: dims[k]); H = [tuple(x[k] for k in [f] + [k for k in range(3) if k != f]) for x in H]
        if not tight_lp(H): continue
        out = Q_format_model(H)
        if out is None: continue
        Hp, Bm, Cm = out; d = len(Bm); B, C = np.array(Bm), np.array(Cm)
        steps = 0; status = None
        while True:
            if B.sum() + C.sum() == 2 * d: status = 'monomial'; break
            nxt = shrink(Hp, B, C, d)
            if nxt is None: status = 'stuck'; break
            B, C = nxt; steps += 1
            D, canc = analyse(Hp, B, C, d)
            if D is None: status = 'BUG limit not full'; break
        st[status] += 1
        if status != 'monomial': print(status, Hp, Bm, Cm, flush=True)
    print('STATS', dict(st))
