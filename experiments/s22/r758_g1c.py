# Round 758: G1 general abstract enumeration. Pair cells x, xb (group p) and y, yb (group p'). Children's critical
# j-cells u_k share their b-value with one pair cell and their c-value with a pair cell of the other group. Plus pair
# sharings. Find configurations where no pair-local choice protects all children; then test them with the four rules
# (reduced model on a concrete support with children groups) and tightness.
import itertools
from r725_red import reduced_model
from r666_lin import tight_lp
P = ['x', 'xb']; Pp = ['y', 'yb']; pair = P + Pp
crit = [('x', 'y'), ('y', 'x'), ('xb', 'yb'), ('yb', 'xb')]   # allowed by S3: children of p use e_i-cells x (i-cell of p), y (j-cell of p'); children of p' use e_j-cells
fails = []
for k in range(1, 5):
    for kids in itertools.combinations(crit, k):
        usedb = [a for a, b in kids]; usedc = [b for a, b in kids]
        if len(set(usedb)) < len(usedb) or len(set(usedc)) < len(usedc): continue
        freeb = [c for c in pair if c not in usedb]; freec = [c for c in pair if c not in usedc]
        bpairs = [None] + [(a, b) for a in freeb for b in freeb if a in P and b in Pp]
        cpairs = [None] + [(a, b) for a in freec for b in freec if a in P and b in Pp]
        for bs in bpairs:
            for cs in cpairs:
                if bs and cs and set(bs) == set(cs): continue
                bl = {c: c for c in pair}; cl = {c: c for c in pair}
                if bs: bl[bs[1]] = bl[bs[0]]
                if cs: cl[cs[1]] = cl[cs[0]]
                ok = False
                for a in P:
                    for b in Pp:
                        if bl[a] == bl[b] or cl[a] == cl[b]: continue
                        ua = [c for c in P if c != a][0]; ub = [c for c in Pp if c != b][0]
                        if any(bl[w] in (bl[a], bl[b]) and cl[w] in (cl[a], cl[b]) for w in (ua, ub)): continue
                        # children protected: u killed iff both its b-source and c-source picked
                        if any({ka, kb} <= {a, b} for ka, kb in kids): continue
                        ok = True
                if not ok: fails.append((kids, bs, cs))
print('failing abstract configurations', len(fails))
for f in fails[:20]: print(f)
