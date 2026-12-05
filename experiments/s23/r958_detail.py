import sys
exec(open('r958_pq.py').read().split("if __name__ == '__main__':")[0])
CL = parse("x0 x0 x0 ; -x0 -x0 -x0"); cells = build(1, 2); H, dims = relabel(cells)
f, c, tm = pq_at_least(H, 12, 100)
S = [H[i] for i in f]
print('S', S)
print('pairwise disjoint:', all(all(a[k] != b[k] for k in range(3)) for a, b in itertools.combinations(S, 2)))
vals = [set(x[k] for x in S) for k in range(3)]
box = [x for x in H if all(x[k] in vals[k] for k in range(3))]
print('box cells', len(box), 'extra cells', [x for x in box if x not in S])
# exact count of transversals
by1 = {}
for x in box: by1.setdefault(x[0], []).append(x)
rows = sorted(by1)
def rec(i, u2, u3):
    if i == len(rows): return 1
    return sum(rec(i + 1, u2 | {x[1]}, u3 | {x[2]}) for x in by1[rows[i]] if x[1] not in u2 and x[2] not in u3)
print('exact transversal count', rec(0, frozenset(), frozenset()))
print('which cells (cycle index vs clause): indices', sorted(f))
