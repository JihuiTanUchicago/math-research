"""Shared toy circuit enumerator for audit run 255 (Python 3 standard library).
Basis {AND, OR, NOT}, constants 0 and 1 and the input variables are free; size = number of gates.
Truth tables on nv variables are integers with 2^nv bits; bit a (address a, 0 <= a < 2^nv) is the value at a.
Variable 0 is the MOST significant address bit, so that fixing leading variables gives contiguous intervals."""

def var_tables(nv):
    N = 1 << nv
    full = (1 << N) - 1
    vs = []
    for i in range(nv):
        t = 0
        for a in range(N):
            if (a >> (nv - 1 - i)) & 1:
                t |= 1 << a
        vs.append(t)
    return vs, full

def easy_by_size(nv, s):
    """dict: truth table -> least number of gates (<= s), by exhaustive enumeration of all DAG circuits."""
    vs, full = var_tables(nv)
    best = {}
    count = [0]
    def rec(nodes, g):
        count[0] += 1
        for t in nodes:
            if best.get(t, 99) > g:
                best[t] = g
        if g == s:
            return
        m = len(nodes)
        for i in range(m):
            rec(nodes + [full ^ nodes[i]], g + 1)
            for j in range(i + 1, m):
                rec(nodes + [nodes[i] & nodes[j]], g + 1)
                rec(nodes + [nodes[i] | nodes[j]], g + 1)
    rec([0, full] + vs, 0)
    return best, count[0]
