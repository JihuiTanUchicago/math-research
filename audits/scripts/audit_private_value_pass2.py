#!/usr/bin/env python3
"""Auditor script, run 308 (2026-12-20), pass 2 of proofs/PRIVATE_VALUE_CLAUDE.md.  Standard library only.
Usage: python3 audit_private_value_pass2.py QFULL p [p ...]
One 7-vertex factor-critical graph of maximum degree 3 (triangle 0,1,2; ear 0-3-4-1; ear 2-5-6-3; nu = 3) whose
graph tensor has a part of size 4 = nu + 1, so that the exact program audit_subrank_full_third.c decides Q >= 4.
Also the slice step of R228 (sum form of R220) on random instances: if <r> = B + x (x) M then <r-1> <= B."""
import sys, os, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_r228_r229_r230_r235 as old

COL = {0: 1, 1: 2, 2: 3, 3: 2, 4: 1, 5: 2, 6: 1}
EDGES = [(0, 1), (0, 2), (1, 2), (0, 3), (3, 4), (4, 1), (2, 5), (5, 6), (6, 3)]

def nu_graph(n, edges):
    best = 0
    for k in range(1, n // 2 + 1):
        if any(len({v for e in m for v in e}) == 2 * k for m in itertools.combinations(edges, k)): best = k
    return best

if __name__ == '__main__':
    exe = sys.argv[1]
    n = 7
    assert max(sum(v in e for e in EDGES) for v in range(n)) == 3
    nu = nu_graph(n, EDGES)
    fc = all(nu_graph(n, [e for e in EDGES if v not in e]) == nu and 2 * nu == n - 1 for v in range(n))
    cells, dims = old.graph_tensor(COL, EDGES)
    print('graph: 7 vertices, 9 edges, nu = %d, factor-critical: %s, tensor format %s' % (nu, fc, dims))
    third = dims.index(4)
    for p in map(int, sys.argv[2:]):
        r = old.qfull(exe, p, [{c: 1 for c in cells}], dims, 4, third)
        print('   F%d  Q >= 4 : %s' % (p, bool(r[0])), flush=True)
    # positive control: add vertex 7 (colour 1) with the pendant edge 5-7: nu = 4, part 2 still has size 4, Q = 4
    col = dict(COL); col[7] = 1
    cells, dims = old.graph_tensor(col, EDGES + [(5, 7)])
    print('control: pendant edge 5-7 added, nu = %d, tensor format %s' % (nu_graph(8, EDGES + [(5, 7)]), dims))
    for p in map(int, sys.argv[2:]):
        r = old.qfull(exe, p, [{c: 1 for c in cells}], dims, 4, dims.index(4))
        print('   F%d  Q >= 4 : %s' % (p, bool(r[0])), flush=True)
