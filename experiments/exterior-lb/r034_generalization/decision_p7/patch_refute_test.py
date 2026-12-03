"""Compare the Boolean refuter against exhaustive truth tables on tiny systems."""
from random import Random
from time import monotonic
from patch_refute import reduce_system

rng=Random(73193)
counts=[0,0]
for n in range(1,6):
    for sample in range(100):
        rules=[(rng.randrange(2),[(rng.randrange(2**(n+1)),rng.randrange(2**(n+1))) for _ in range(rng.randint(1,4))]) for _ in range(rng.randint(2,10))]
        def passes(x):
            def val(mask): return ((1|(x<<1))&mask).bit_count()%2
            return all(sum(val(a)*val(b) for a,b in terms)%2==rhs for rhs,terms in rules)
        sat=any(passes(x) for x in range(2**n))
        stats=dict(contradictions=0,linear_steps=0,splits=0)
        result=reduce_system(n,rules,monotonic()+3,stats)
        assert result== (not sat)
        counts[int(sat)] += 1
print('truth-table comparisons',sum(counts),'unsatisfiable',counts[0],'satisfiable',counts[1])
