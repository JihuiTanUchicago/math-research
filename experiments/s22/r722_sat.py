# Round 722: SAT version of the R155 certificate. Variables: zero/nonzero status of every coordinate of every value
# vector (b- and c-values), a case per group (R154: S_p of size 2, or S_p = {i} with type b or c), an SDR of the S_p.
# Constraints (all necessary for the actual zero pattern of a full restriction, over any field):
# case zeroing; for i in S_p some cell has b[i] c[i] != 0; every other entry (j, k) of M_p is a sum of the two cell
# terms that vanishes, so the two terms are both zero or both nonzero (a lone nonzero product is impossible);
# rank-2 groups: the four vectors are nonzero and the two b's (c's) are not both supported on one coordinate.
# UNSAT => no full restriction over any field. This is stronger than the propagation of R155 (a total pattern).
import itertools
from pysat.solvers import Cadical153
from pysat.formula import IDPool
from pysat.card import CardEnc
def sat_full_pattern(H):
    d = 1 + max(x[0] for x in H); G = [[x for x in H if x[0] == p] for p in range(d)]
    pool = IDPool(); cl = []
    zb = lambda v, i: pool.id(('b', v, i)); zc = lambda u, i: pool.id(('c', u, i))
    def term(x, j, k):
        t = pool.id(('t', x, j, k)); cl.extend([[-t, zb(x[1], j)], [-t, zc(x[2], k)], [t, -zb(x[1], j), -zc(x[2], k)]]); return t
    opts = [(frozenset(s), '') for s in itertools.combinations(range(d), 2)] + [(frozenset([i]), f) for i in range(d) for f in 'bc']
    for p in range(d):
        cv = [pool.id(('case', p, o)) for o in opts]
        cl.extend(CardEnc.equals(lits=cv, bound=1, vpool=pool).clauses)
        g = G[p]
        for o, c in zip(opts, cv):
            S, f = o
            for x in g:
                for i in range(d):
                    if i in S: continue
                    if len(S) == 2 or f == 'b': cl.append([-c, -zb(x[1], i)])
                    if len(S) == 2 or f == 'c': cl.append([-c, -zc(x[2], i)])
            for i in S: cl.append([-c] + [term(x, i, i) for x in g])
            for j in range(d):
                if j in S: continue
                if len(g) == 2: cl.extend([[-c, -term(g[0], j, j), term(g[1], j, j)], [-c, term(g[0], j, j), -term(g[1], j, j)]])
                else: cl.append([-c, -term(g[0], j, j)])
            if len(S) == 2:
                i, j = sorted(S)
                for x in g:
                    cl.append([-c, zb(x[1], i), zb(x[1], j)]); cl.append([-c, zc(x[2], i), zc(x[2], j)])
                if len(g) == 2:
                    for k, l in ((i, j), (j, i)):   # not both b's supported only on k
                        cl.append([-c, zb(g[0][1], l), zb(g[1][1], l)]); cl.append([-c, zc(g[0][2], l), zc(g[1][2], l)])
        for j, k in itertools.permutations(range(d), 2):
            if len(g) == 2: cl.extend([[-term(g[0], j, k), term(g[1], j, k)], [term(g[0], j, k), -term(g[1], j, k)]])
            else: cl.append([-term(g[0], j, k)])
    # SDR of the supports
    pi = [[pool.id(('pi', p, i)) for i in range(d)] for p in range(d)]
    for p in range(d): cl.extend(CardEnc.equals(lits=pi[p], bound=1, vpool=pool).clauses)
    for i in range(d): cl.extend(CardEnc.atmost(lits=[pi[p][i] for p in range(d)], bound=1, vpool=pool).clauses)
    for p in range(d):
        for i in range(d):
            cl.append([-pi[p][i]] + [pool.id(('case', p, o)) for o in opts if i in o[0]])
    S = Cadical153(bootstrap_with=cl); r = S.solve(); S.delete(); return r
if __name__ == '__main__':
    import ast, sys, time
    for src in ('r694_d3.txt', 'r705_d4.txt'):
        L = [ast.literal_eval(l) for l in open(src).read().splitlines() if l.startswith('[')]
        t0 = time.time(); res = [sat_full_pattern(H) for H in L]
        print(src, 'instances', len(L), 'SAT (pattern exists)', sum(res), 'time %.1f' % (time.time() - t0), flush=True)
