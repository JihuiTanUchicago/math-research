# Round 776: strengthened circuit propagation rule (R176). Sound pattern-level rule:
#  (a') chained ratio transfer on any column set J (row i outside J) with parallel classes (union-find), both sides;
#  (b') a diagonal list (circuit D_p = M_p + N_p M_q, or non-circuit M_g) whose terms use a single c-class (or b-class)
#       has rank one, so equals s E_kk at its SDR index k: every vector of that class must have support {k};
#  (c)  D_kk forced zero (no term with b[k] c[k] nonzero) contradicts the SDR.
import pickle, sys, itertools
def rule(H, q, circ, pat, sdr, others, r, verbose=False):
    supp = {}
    for (kind, v, i), bit in pat.items():
        supp.setdefault((kind, v), set())
        if bit: supp[(kind, v)].add(i)
    S = lambda kind, v: frozenset(supp.get((kind, v), ()))
    par = {}
    def find(x):
        while par.get(x, x) != x: x = par[x]
        return x
    qc = [x for x in H if x[0] == q]
    lists = [([x for x in H if x[0] == p] + qc, sdr[p]) for p in circ] + [([x for x in H if x[0] == g], k) for g, k in others.items()]
    for terms, k in lists:
        if not any(k in S('b', x[1]) and k in S('c', x[2]) for x in terms):
            if verbose: print('contradiction (c): forced zero at SDR', k, terms)
            return True
    changed = True
    while changed:
        changed = False
        for terms, k in lists:
            for side in ('c', 'b'):
                oth = 'b' if side == 'c' else 'c'
                gi, oi = (2, 1) if side == 'c' else (1, 2)
                for i in range(r):
                    cols = [j for j in range(r) if j != i]
                    for sz in range(2, len(cols) + 1):
                        for J in itertools.combinations(cols, sz):
                            J = set(J)
                            hit = [x for x in terms if i in S(oth, x[oi]) and (S(side, x[gi]) & J)]
                            cls = {}
                            for x in hit: cls.setdefault(find((side, x[gi])), []).append(x)
                            if len(cls) != 2 or any(len(v) != 1 for v in cls.values()): continue
                            (A, _), (B, _) = cls.items()
                            y, z = cls[A][0][gi], cls[B][0][gi]
                            if S(side, y) and S(side, z) and S(side, y) | S(side, z) <= J:
                                par[find((side, z))] = find((side, y)); changed = True
                                if verbose: print('parallel', side, y, z, 'J', sorted(J), 'row', i)
    for terms, k in lists:
        for side, gi in (('c', 2), ('b', 1)):
            roots = {find((side, x[gi])) for x in terms}
            if len(roots) == 1:
                bad = [x[gi] for x in terms if S(side, x[gi]) != {k}]
                if bad:
                    if verbose: print('contradiction (b\'): list', terms, 'single', side, 'class, SDR', k, 'bad', bad)
                    return True
    return False
if __name__ == '__main__':
    for f in sys.argv[1:]:
        H, q, circ, pat, sdr, r = pickle.load(open(f, 'rb'))
        used = set(sdr.values())
        others = {g: [i for i in range(r) if i not in used][0] for g in set(x[0] for x in H) if g != q and g not in circ}
        print(f, 'others', others, 'fires:', rule(H, q, circ, pat, sdr, others, r, verbose=True))
