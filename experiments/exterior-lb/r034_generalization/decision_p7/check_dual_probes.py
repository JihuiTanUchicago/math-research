"""Compare kernel tests with explicit row spans, then size the two encodings."""
from itertools import combinations, product
from random import Random
from decide import code_target
from pure_probes import add_constraints


def check(rows, width):
    kernel = [x for x in range(1 << width)
              if all((x & row).bit_count() % 2 == 0 for row in rows)]
    span = {0}
    for row in rows:
        span |= {x ^ row for x in span}
    for i in range(width):
        assert all(not (x >> i & 1) for x in kernel) == (1 << i in span)


def main():
    for rows in product(range(8), repeat=3):
        check(rows, 3)
    print("3x3 matrices: 512; all 1536 anchor tests agree")
    rng = Random(34210)
    for k in range(1, 21):
        for _ in range(50):
            check([rng.randrange(128) for _ in range(k)], 7)
    print("seven-coordinate matrices: 1000; all 7000 anchor tests agree")
    pairs = list(combinations(range(23), 2))
    index = {pair:j for j,pair in enumerate(pairs)}
    active = [[f"{side}{i}_{j}" for j in range(len(pairs))]
              for i in range(7) for side in "ab" if side=="b" or i>=4]
    for dual in (False, True):
        lines = []
        add_constraints(lines, code_target(7,3), active, index, set(), cube=(0,2), dual=dual)
        print("dual",dual,"assertions",sum(s.startswith("(assert ") for s in lines),
              "SMT-LIB bytes",len(("\n".join(lines)+"\n").encode()))


if __name__=="__main__":
    main()
