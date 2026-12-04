"""Extract a checkable joint cubic row combination at a single pure edge."""
from itertools import combinations
from mixed_joint import slots

slot_id = {s:i for i,s in enumerate(slots)}


def certificate(linears, targets):
    pencil = {1:[p[0] for p in linears],2:[p[1] for p in linears],
              3:[p[0]^p[1] for p in linears]}
    columns = {a:{v:sum(((f>>v)&1)<<i for i,f in enumerate(forms))
                  for v in range(2,23)} for a,forms in pencil.items()}
    incident = sorted({(u,v) for row in targets for q in row
                       for u,v in combinations([j for j in range(2,23) if q>>j&1],2)})
    best = None
    for u,v in incident:
        basis = {}
        # All three pencils are harmless even when the third is redundant.
        for a in (1,2,3):
            if columns[a][u] or columns[a][v]:
                continue
            for w in range(2,23):
                if w in (u,v):
                    continue
                q = (1<<u)|(1<<v)|(1<<w)
                trace = sum(1<<slot_id[r,q] for r in (0,1) if a>>r&1)
                rhs = sum(q in targets[r] for r in (0,1) if a>>r&1)%2
                x = columns[a][w]
                while x:
                    k = x.bit_length()
                    if k not in basis:
                        basis[k] = x,rhs,trace
                        break
                    y,b,t = basis[k]
                    x ^= y
                    rhs ^= b
                    trace ^= t
                else:
                    if rhs and (best is None or trace.bit_count()<best.bit_count()):
                        best = trace
    if best is not None:
        return [i for i in range(len(slots)) if best>>i&1]
    return None
