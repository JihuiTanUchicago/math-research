#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 299): proofs/ACYCLIC_REDUCTION_CLAUDE.md (R218), part (i).
Item left by pass 1: the unsatisfiable direction of "nu_ind(Z(phi)) = t(phi) iff phi satisfiable"
was never tested on the ACYCLIC supports (modified colouring (C2)), only on the cell graph (run 33).
Here: supports built with the (C2) colouring (builder of audit_acyclic_cover.py), and nu_ind decided by a
NEW exact branch and bound that works from the DEFINITION of an induced matching of a support
(cells pairwise distinct in every coordinate; no other cell in S_1 x S_2 x S_3); Lemma A0 is not used.
Formulas: the unsatisfiable 8-clause formula on 3 variables (all sign patterns), its 8 satisfiable
subformulas with one clause removed, and random formulas with 4 variables and 8 to 14 clauses
(a mix of satisfiable and unsatisfiable). Standard library only.
usage: audit_acyclic_pass2_unsat.py SEED NRANDOM
"""
import sys, os, random, itertools, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_acyclic_cover as A
sys.setrecursionlimit(10000)

def exists_im(Z, order, target):
    """is there an induced matching of size >= target (definition)."""
    n = len(Z)
    used = [dict(), dict(), dict()]          # value -> chosen cell
    state = [0] * n
    byval = {}
    for v, z in enumerate(Z):
        for f in range(3): byval.setdefault((f, z[f]), []).append(v)
    # consecutive cells of 'order' sharing a value cannot both be chosen: bound by runs
    share = [False] * n
    for j in range(1, n):
        share[j] = any(Z[order[j]][f] == Z[order[j - 1]][f] for f in range(3))
    def free(v): return all(Z[v][f] not in used[f] for f in range(3))
    def boxed(v): return all(Z[v][f] in used[f] for f in range(3))
    def bound(i):
        b = 0; run = 0
        for j in range(i, n):
            v = order[j]
            if free(v):
                if run and share[j]: run += 1
                else: b += (run + 1) // 2; run = 1
            else:
                b += (run + 1) // 2; run = 0
        return b + (run + 1) // 2
    nodes = [0]
    def rec(i, size):
        nodes[0] += 1
        if size + bound(i) < target: return None
        if i == n:
            S = [v for v in range(n) if state[v] == 1]
            # definition, checked in full at the leaf
            for f in range(3): assert len({Z[v][f] for v in S}) == len(S)
            Sf = [{Z[v][f] for v in S} for f in range(3)]
            for v in range(n):
                if state[v] != 1 and all(Z[v][f] in Sf[f] for f in range(3)): return None
            return S
        v = order[i]
        if free(v):
            state[v] = 1
            for f in range(3): used[f][Z[v][f]] = v
            # a cell already decided OUT whose three values are now used is in the box (used only grows)
            ok = True
            for f in range(3):
                for w in byval[(f, Z[v][f])]:
                    if state[w] == -1 and boxed(w): ok = False
            r = rec(i + 1, size + 1) if ok else None
            for f in range(3): del used[f][Z[v][f]]
            state[v] = 0
            if r is not None: return r
        state[v] = -1
        r = None if boxed(v) else rec(i + 1, size)
        state[v] = 0
        return r
    return rec(0, 0), nodes[0]

def run(phi, rng):
    Z, cells, idx, edges, cyc, attach_col, occ, t, reqs = A.build_with(phi, lambda x, L, req: A.colour_rule(L, req, rng))
    A.N.check_support(Z)
    assert A.bc_forest(Z)
    order = [idx[('c', ci)] for ci in range(len(phi))] + [v for xv in cyc for v in cyc[xv]]
    over, n1 = exists_im(Z, order, t + 1); assert over is None, "nu_ind > t"
    S, n2 = exists_im(Z, order, t)
    a = A.N.sat(phi)
    assert (S is not None) == (a is not None), "nu_ind = t iff satisfiable FAILS"
    if a is None:
        S1, _ = exists_im(Z, order, t - 1)       # how far below t
        low = S1 is not None
    else: low = None
    return len(Z), t, a is not None, n1 + n2, low

if __name__ == "__main__":
    seed = int(sys.argv[1]); num = int(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    unsat = [tuple(s * v for s, v in zip(sg, (1, 2, 3))) for sg in itertools.product((1, -1), repeat=3)]
    print("8 clauses, unsatisfiable (cells, t, sat, nodes, nu_ind = t-1):", run(unsat, rng), "%.1fs" % (time.time() - t0), flush=True)
    for d in range(8):
        print(" minus clause %d:" % d, run(unsat[:d] + unsat[d + 1:], rng), "%.1fs" % (time.time() - t0), flush=True)
    st = {}
    for it in range(num):
        phi = A.rand_phi(rng, 4, rng.randint(8, 14))
        r = run(phi, rng); st[(r[2], r[4])] = st.get((r[2], r[4]), 0) + 1
    print("random, 4 variables, 8..14 clauses: (satisfiable, nu_ind = t-1 if unsat) -> count:", st, "%.1fs" % (time.time() - t0))
