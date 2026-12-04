# Round 822: the combinatorial condition behind W_k + R199 (OPEN_PROBLEMS 'W_k'). For an R136 instance, a structured
# decomposition into q = t + m slice parts (each variable cycle paired along one parity, each clause cell alone in the
# slice of one of its values). Condition C_k: for EVERY removal of k parts, some leg part of the remainder has no
# perfect induced matching (nu_ind(part) < number of its leg slices). With W_k, Lemma F and R199, C_k for k = q - Q_target
# rules out Q = q - k. Report how many structured decompositions satisfy C_k.
import itertools, sys
from r814_ess import nu_ind
from r644_sat import build, support
def decompositions(V, cells):
    cyc = {}
    for i, v in enumerate(V):
        if v[0] == 'v': cyc.setdefault(v[1], []).append(i)
    clauses = [i for i, v in enumerate(V) if v[0] == 'c']
    for pc in itertools.product(range(2), repeat=len(cyc)):
        for lc in itertools.product(range(3), repeat=len(clauses)):
            parts = []
            for k, idx in zip(pc, cyc.values()):
                L = len(idx)
                for i in range(k, L + k, 2):
                    a, b = idx[i % L], idx[(i + 1) % L]
                    f = next(f for f in range(3) if cells[a][f] == cells[b][f])
                    parts.append((f, [a, b]))
            for c, f in zip(clauses, lc): parts.append((f, [c]))
            yield (pc, lc), parts
def full_ok(parts, cells):
    # True if every leg part has a perfect induced matching
    for leg in range(3):
        P = [p for p in parts if p[0] == leg]
        if not P: continue
        sub = [cells[i] for _, ids in P for i in ids]
        if nu_ind(sub) < len(P): return False
    return True
def check(cl, nv, k):
    V, E = build(nv, cl); cells = support(V, E); good = 0; tot = 0
    for key, parts in decompositions(V, cells):
        tot += 1
        if all(not full_ok([p for j, p in enumerate(parts) if j not in R], cells) for R in itertools.combinations(range(len(parts)), k)):
            good += 1
    return len(cells), len(parts), tot, good
if __name__ == '__main__':
    for name, nv, cl in [('1 clause', 3, [(1, 2, 3)]), ('2 clauses (satisfiable)', 3, [(1, 2, 3), (-1, -2, -3)])]:
        for k in (0, 1, 2):
            n, q, tot, good = check(cl, nv, k)
            print(name, 'cells', n, 'q', q, 'k', k, 'decompositions', tot, 'satisfying C_k', good, flush=True)
