# Round 734: human-readable minimal core of the reduced C712 system for small obstructions. Each rule instance gets
# a selector literal; the solver core is shrunk to a minimal unsatisfiable set (deletion-based) and printed.
import ast, itertools, sys
from pysat.solvers import Minisat22
def build(H):
    d = 1 + max(x[0] for x in H); G = [[x for x in H if x[0] == p] for p in range(d)]
    nb = 1 + max(x[1] for x in H); nc = 1 + max(x[2] for x in H); cnt = [0]
    def new():
        cnt[0] += 1; return cnt[0]
    ZB = [[new() for i in range(d)] for v in range(nb)]; ZC = [[new() for i in range(d)] for u in range(nc)]
    base = []; rules = {}   # name -> list of clauses
    T = {}
    def term(x, j, k):
        if (x, j, k) not in T:
            t = new(); b, c = ZB[x[1]][j], ZC[x[2]][k]; base.extend([[-t, b], [-t, c], [t, -b, -c]]); T[(x, j, k)] = t
        return T[(x, j, k)]
    opts = [(frozenset(s), '') for s in itertools.combinations(range(d), 2)] + [(frozenset([i]), f) for i in range(d) for f in 'bc']
    CASE = [[new() for o in opts] for p in range(d)]
    for p in range(d):
        cv = CASE[p]; base.append(list(cv)); base.extend([[-a, -b] for a, b in itertools.combinations(cv, 2)])
        g = G[p]
        for (S, f), c in zip(opts, cv):
            name = 'g%d case %s%s' % (p, ''.join(map(str, sorted(S))), f)
            cls = []
            for x in g:
                for i in range(d):
                    if i in S: continue
                    if len(S) == 2 or f == 'b': cls.append([-c, -ZB[x[1]][i]])
                    if len(S) == 2 or f == 'c': cls.append([-c, -ZC[x[2]][i]])
            rules[name + ' zeroing'] = cls
            for i in S: rules[name + ' carrier at %d' % i] = [[-c] + [term(x, i, i) for x in g]]
        for j, k in itertools.permutations(range(d), 2):
            rules['g%d pairing (%d,%d)' % (p, j, k)] = [[-term(g[0], j, k), term(g[1], j, k)], [term(g[0], j, k), -term(g[1], j, k)]]
    PI = [[new() for i in range(d)] for p in range(d)]
    for p in range(d): base.append(list(PI[p])); base.extend([[-a, -b] for a, b in itertools.combinations(PI[p], 2)])
    for i in range(d): base.extend([[-PI[p][i], -PI[q][i]] for p, q in itertools.combinations(range(d), 2)])
    for p in range(d):
        for i in range(d): rules['g%d SDR link %d' % (p, i)] = [[-PI[p][i]] + [CASE[p][k] for k, o in enumerate(opts) if i in o[0]]]
    sel = {}
    cl = list(base)
    for name, cls in rules.items():
        s = new(); sel[name] = s
        for c in cls: cl.append(c + [-s])
    return cl, sel
def minimal_core(H):
    cl, sel = build(H)
    S = Minisat22(bootstrap_with=cl)
    names = list(sel)
    assert not S.solve(assumptions=[sel[n] for n in names])
    core = [n for n in names if sel[n] in set(S.get_core())]
    i = 0
    while i < len(core):
        trial = core[:i] + core[i + 1:]
        if not S.solve(assumptions=[sel[n] for n in trial]): core = trial
        else: i += 1
    S.delete(); return core
if __name__ == '__main__':
    L = [ast.literal_eval(l) for l in open('r694_d3.txt').read().splitlines() if l.startswith('[')]
    for k in map(int, sys.argv[1:]):
        H = L[k]; core = minimal_core(H)
        print('instance', k, H, 'core size', len(core))
        for n in sorted(core): print('   ', n)
