# Round 778: R176 with certificates. rule() returns (fired, core): core = {(kind, v, i): bit} literals such that EVERY
# pattern agreeing with core (same SDRs) also makes the rule fire, because each step of the derivation only depends on
# the recorded literals (hit / non-hit witnesses, support-in-J zeros, final witness).
import itertools
def rule(H, q, circ, pat, sdr, others, r, verbose=False):
    P = lambda kind, v, i: pat.get((kind, v, i), 0)
    S = lambda kind, v: frozenset(i for i in range(r) if P(kind, v, i))
    par = {}; steps = {}
    def find(x):
        while par.get(x, x) != x: x = par[x]
        return x
    def cert_of(root_set):  # literals of all union steps (sound superset)
        out = {}
        for lits in steps.values(): out.update(lits)
        return out
    qc = [x for x in H if x[0] == q]
    lists = [([x for x in H if x[0] == p] + qc, sdr[p]) for p in circ] + [([x for x in H if x[0] == g], k) for g, k in others.items()]
    for terms, k in lists:
        if not any(k in S('b', x[1]) and k in S('c', x[2]) for x in terms):
            core = {}
            for x in terms:
                if not P('b', x[1], k): core[('b', x[1], k)] = 0
                else: core[('c', x[2], k)] = 0
            return True, core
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
                            hit = [x for x in terms if P(oth, x[oi], i) and (S(side, x[gi]) & J)]
                            cls = {}
                            for x in hit: cls.setdefault(find((side, x[gi])), []).append(x)
                            if len(cls) != 2 or any(len(v) != 1 for v in cls.values()): continue
                            (A, _), (B, _) = cls.items()
                            y, z = cls[A][0][gi], cls[B][0][gi]
                            if find((side, y)) == find((side, z)): continue
                            if not (S(side, y) | S(side, z) <= J): continue
                            lits = {}
                            for x in terms:
                                if x in hit:
                                    lits[(oth, x[oi], i)] = 1
                                    lits[(side, x[gi], min(S(side, x[gi]) & J))] = 1
                                elif not P(oth, x[oi], i): lits[(oth, x[oi], i)] = 0
                                else:
                                    for j in J: lits[(side, x[gi], j)] = 0
                            for v in (y, z):
                                for j in range(r):
                                    if j not in J: lits[(side, v, j)] = 0
                            par[find((side, z))] = find((side, y)); steps[(side, y, z)] = lits; changed = True
    for terms, k in lists:
        for side, gi in (('c', 2), ('b', 1)):
            roots = {find((side, x[gi])) for x in terms}
            if len(roots) == 1:
                bad = [x[gi] for x in terms if S(side, x[gi]) != {k}]
                if bad:
                    core = cert_of(roots); v = bad[0]
                    if not P(side, v, k): core[(side, v, k)] = 0
                    else: core[(side, v, next(j for j in range(r) if j != k and P(side, v, j)))] = 1
                    return True, core
    return False, None
