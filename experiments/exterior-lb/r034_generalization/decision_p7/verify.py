"""Verify a saved SAT model without importing the encoder or Z3."""
import ast
import sys
from collections import Counter
from pathlib import Path


def verify(filename, lam):
    p = 7
    witness = Path(filename).read_text().split("Verified SAT witness: ")[1]
    products = ast.literal_eval(witness.strip())
    assert len(products) == p
    coefficients = Counter()
    pivots = {}
    for a,b in products:
        for factor in (a,b):
            assert len(set(factor)) == len(factor)
            assert all(m.bit_count() == 2 and 0 < m < 2**23 for m in factor)
            pure = {m for m in factor if m & 3 == 0}
            while pure and max(pure) in pivots:
                pure ^= pivots[max(pure)]
            if pure:
                pivots[max(pure)] = pure
        for x in a:
            for y in b:
                if x & y == 0:
                    coefficients[x|y] += 1
    target = {sum(1<<v for v in (r,2+j,9+(r+j)%p,16+(r+lam*j)%p))
              for r in (0,1) for j in range(p)}
    actual = {m for m,c in coefficients.items() if c%2}
    assert actual == target
    print(f"{filename}: products={p}, target_terms={len(actual)}, rho={len(pivots)}")
    return len(pivots)


if __name__ == "__main__":
    assert verify(sys.argv[1],int(sys.argv[2])) == int(sys.argv[3])

