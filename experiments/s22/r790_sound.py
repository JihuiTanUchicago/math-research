# Round 781: soundness test of R176 (r778_rule) and R179 (r780_binom) on genuinely feasible random instances.
# Random c-vectors (random zeros) and N_p; solve the off-diagonal equations linearly for all b-coordinates; take a random
# nullspace vector; keep instances where every b- and c-vector is nonzero and an SDR of nonzero diagonal entries exists.
import pickle, random, itertools, sys, sympy as sp
from r778_rule import rule as r176
from r781_binom import rule as r179
from r790_split import rule as r181
random.seed(int(sys.argv[1])); T = int(sys.argv[2])
sups = [pickle.load(open(f, 'rb'))[0] for f in ['r773_dump_0.pkl', 'r773_dump_1.pkl', 'r777_dump_4_171_1.pkl', 'r778_dump_4_181_1.pkl']]
r = 3; stats = {'tried': 0, 'feasible': 0, 'r176 fired': 0, 'r179 fired': 0, 'r181 fired': 0}
for t in range(T):
    H = random.choice(sups); groups = sorted(set(x[0] for x in H)); q = random.choice(groups)
    rest = [g for g in groups if g != q]; circ = random.sample(rest, random.choice([1, 2])); oth = [g for g in rest if g not in circ and random.random() < 0.5]
    H = [x for x in H if x[0] in circ or x[0] in oth or x[0] == q]
    bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H))
    C = {v: [0 if random.random() < 0.4 else random.choice([-3, -2, -1, 1, 2, 3]) for _ in range(r)] for v in cv}
    if any(not any(C[v]) for v in cv): continue
    N = {p: random.choice([-2, -1, 1, 2, 3]) for p in circ}
    bs = {v: [sp.Symbol('b%d_%d' % (v, i)) for i in range(r)] for v in bv}
    qc = [x for x in H if x[0] == q]
    lists = [([(x, 1) for x in H if x[0] == p] + [(x, N[p]) for x in qc], p) for p in circ] + [([(x, 1) for x in H if x[0] == g], g) for g in oth]
    eqs, diags = [], []
    for cells, g in lists:
        dg = []
        for i in range(r):
            for j in range(r):
                e = sum(w * bs[x[1]][i] * C[x[2]][j] for x, w in cells)
                (eqs if i != j else dg).append(e)
        diags.append(dg)
    allb = [s for v in bv for s in bs[v]]
    A = sp.Matrix([[sp.expand(e).coeff(s) for s in allb] for e in eqs])
    ns = A.nullspace()
    stats['tried'] += 1
    if not ns: continue
    vec = sum((random.choice([-2, -1, 1, 2, 3]) * n for n in ns), sp.zeros(len(allb), 1))
    val = dict(zip(allb, vec))
    B = {v: [val[s] for s in bs[v]] for v in bv}
    if any(not any(B[v]) for v in bv): continue
    D = [[sp.sympify(e).subs(val) for e in dg] for dg in diags]
    sdrs = [p for p in itertools.product(range(r), repeat=len(lists)) if all(D[k][p[k]] != 0 for k in range(len(lists)))]
    if not sdrs: continue
    s_ = random.choice(sdrs); stats['feasible'] += 1
    pat = {}
    for v in bv:
        for i in range(r): pat[('b', v, i)] = int(B[v][i] != 0)
    for v in cv:
        for i in range(r): pat[('c', v, i)] = int(C[v][i] != 0)
    sdr = {p: s_[k] for k, p in enumerate(circ)}; others = {g: s_[len(circ) + k] for k, g in enumerate(oth)}
    if r176(H, q, circ, pat, sdr, others, r)[0]: stats['r176 fired'] += 1; print('R176 FIRED ON FEASIBLE', H, q, circ, pat, sdr, others, flush=True)
    if r179(H, q, circ, pat, sdr, others, r)[0]: stats['r179 fired'] += 1; print('R179 FIRED ON FEASIBLE', H, q, circ, pat, sdr, others, flush=True)
    if r181(H, q, circ, pat, sdr, others, r)[0]: stats['r181 fired'] += 1; print('R181 FIRED ON FEASIBLE', H, q, circ, pat, sdr, others, flush=True)
    if t % 200 == 0: print('progress', t, stats, flush=True)
print('FINAL', stats, flush=True)
