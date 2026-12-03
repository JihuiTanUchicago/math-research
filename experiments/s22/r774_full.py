# Round 774: long exact Groebner decision for a dumped joint circuit system (s of the first circuit group fixed to 1).
import pickle, sys, time
import sympy as sp
H, q, circ, pat, sdr, r = pickle.load(open(sys.argv[1], 'rb'))
syms = {}; nz = []
def co(kind, v, i):
    if not pat[(kind, v, i)]: return 0
    nm = '%s%d_%d' % (kind, v, i)
    if nm not in syms: syms[nm] = sp.Symbol(nm); nz.append(syms[nm])
    return syms[nm]
qc = [x for x in H if x[0] == q]; eqs = []
for t, p in enumerate(circ):
    Np = sp.Symbol('N%d' % p); nz.append(Np)
    sp_ = sp.Integer(1) if t == 0 else sp.Symbol('s%d' % p)
    if t: nz.append(sp_)
    cells = [(x, 1) for x in H if x[0] == p] + [(x, Np) for x in qc]
    for i in range(r):
        for j in range(r):
            e = sum(w * co('b', x[1], i) * co('c', x[2], j) for x, w in cells)
            if i != j: eqs.append(sp.expand(e))
            elif i == sdr[p]: eqs.append(sp.expand(e - sp_))
for g in range(1 + max(x[0] for x in H)):
    if g == q or g in circ: continue
    cells = [x for x in H if x[0] == g]
    if not all(('b', x[1], 0) in pat and ('c', x[2], 0) in pat for x in cells): continue
    sg = sp.Symbol('sg%d' % g); nz.append(sg)
    io = [i for i in range(r) if i not in sdr.values()][0]
    for i in range(r):
        for j in range(r):
            e = sum(co('b', x[1], i) * co('c', x[2], j) for x in cells)
            if i != j: eqs.append(sp.expand(e))
            elif i == io: eqs.append(sp.expand(e - sg))
    print('added group', g, 'with SDR index', io, flush=True)
T_ = sp.Symbol('T_'); pr = sp.Integer(1)
for z in nz: pr *= z
eqs.append(pr * T_ - 1)
gens = list(dict.fromkeys(nz)) + [T_]
print('vars', len(gens), 'eqs', len(eqs), flush=True)
t0 = time.time()
G = sp.groebner(eqs, *gens, order='grevlex')
print('RESULT', sys.argv[1], 'infeasible' if G.exprs == [1] else 'feasible (basis size %d)' % len(G.exprs), round(time.time() - t0), flush=True)
