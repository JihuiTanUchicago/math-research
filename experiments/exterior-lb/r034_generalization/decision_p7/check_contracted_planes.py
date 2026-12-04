"""Compare contraction ranks with direct determinants over every six-dimensional ambient subspace."""
from itertools import combinations, permutations
from audit_block_lines import basis
from audit_contracted_planes import rank_probe

blocks = ((0,1,2),(3,4,5))
total = feasible = rejected = 0
for dim in range(7):
    for pivots in combinations(range(6),dim):
        free = [(i,j) for i,p in enumerate(pivots) for j in range(p+1,6) if j not in pivots]
        for mask in range(1<<len(free)):
            rows = [1<<p for p in pivots]
            for k,(i,j) in enumerate(free):
                rows[i] |= ((mask>>k)&1)<<j
            cols = [sum(((v>>j)&1)<<i for i,v in enumerate(rows)) for j in range(6)]
            vanishes = all(sum((a>>i & b>>j & c>>k & 1) for B in blocks for i,j,k in permutations(B))%2==0
                           for a,b,c in combinations(rows,3))
            failed = any(rank>active for rank,active in (rank_probe(cols,blocks,1<<i) for i in range(dim)))
            assert not (vanishes and failed)
            total += 1
            feasible += vanishes
            rejected += failed
print('two-block subspaces',total,'cubic vanishing',feasible,'rejected',rejected,'false exclusions',0)
