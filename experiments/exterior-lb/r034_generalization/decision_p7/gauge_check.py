"""Calibrate the full-rank symplectic gauge against an actual Z3 witness."""
import ast
from itertools import combinations
from pathlib import Path
from verify import verify


def normalize(products):
    masks = [(1 << i) | (1 << j) for i,j in combinations(range(23),2)]
    pure_order = [i for i in reversed(range(len(masks))) if masks[i] & 3 == 0]
    rows = [[sum(1 << i for i,m in enumerate(masks) if m in side)
             for side in pair] for pair in products]
    gram = [0] * len(masks)
    for i in range(len(masks)):
        for a,b in rows:
            if a >> i & 1:
                gram[i] ^= b
            if b >> i & 1:
                gram[i] ^= a
    normalized = []
    for _ in products:
        v = next(i for i in pure_order if gram[i])
        w = next(i for i in pure_order if gram[v] >> i & 1)
        a,b = gram[w],gram[v]
        for i in range(len(masks)):
            if a >> i & 1:
                gram[i] ^= b
            if b >> i & 1:
                gram[i] ^= a
        normalized.append([[m for i,m in enumerate(masks) if row >> i & 1] for row in (a,b)])
    assert not any(gram)
    for k,(a,b) in enumerate(normalized):
        v = next(i for i in pure_order if masks[i] in a)
        w = next(i for i in pure_order if masks[i] in b)
        assert pure_order.index(v) < pure_order.index(w) and masks[w] not in a
        for pair in normalized[k+1:]:
            for side in pair:
                assert pure_order.index(v) < next(j for j,i in enumerate(pure_order) if masks[i] in side)
                assert masks[w] not in side
    return normalized


if __name__ == "__main__":
    source = Path("cal-2-template.log").read_text().split("Verified SAT witness: ")[1]
    witness = normalize(ast.literal_eval(source))
    filename = "normalized-control.log"
    Path(filename).write_text("Verified SAT witness: " + repr(witness) + "\n")
    assert verify(filename,2) == 14
    print("All seven symplectic pivot pairs satisfy the unrestricted full-rank gauge.")
