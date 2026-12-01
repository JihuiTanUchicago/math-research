"""Check paired shears on dense labeled rows with a prescribed pure rank."""
from random import Random


def gram(rows, width):
    columns = [0] * width
    for a, b in rows:
        for v in range(width):
            if a >> v & 1:
                columns[v] ^= b
            if b >> v & 1:
                columns[v] ^= a
    return columns


def rank(vectors):
    pivots = {}
    for row in vectors:
        while row:
            pivot = row.bit_length()
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def check(rho, rng):
    k = 14 - rho
    width, pure_width = 31, 21
    mask = (1 << pure_width) - 1
    def mixed():
        return rng.getrandbits(width - pure_width) << pure_width
    pairs = [[mixed(), mixed() | rng.getrandbits(pure_width)] for _ in range(k)]
    pivot_columns = []
    for j in range(7-k):
        pair = []
        for t in range(2):
            col = 2*j+t
            row = (rng.getrandbits(pure_width-col-1) << (col+1)) | (1 << col)
            if t == 0:
                row &= ~(1 << (col+1))
            pivot_columns.append(col)
            pair.append(row | mixed())
        pairs.append(pair)
    if rank([v & mask for pair in pairs for v in pair]) != rho:
        return False
    before = gram(pairs,width)
    for i in range(k):
        for slot,col in enumerate(pivot_columns):
            j,t = k+slot//2,slot%2
            if pairs[i][1] >> col & 1:
                pairs[i][1] ^= pairs[j][t]
                pairs[j][1-t] ^= pairs[i][0]
        assert all(not (pairs[i][1] >> c & 1) for c in pivot_columns)
    assert before == gram(pairs,width)
    assert rank([v & mask for pair in pairs for v in pair]) == rho
    return True


if __name__ == "__main__":
    rng = Random(3410)
    for rho in range(9,14):
        passed = 0
        while passed < 250:
            passed += check(rho,rng)
        print("rho",rho,"full Gram and rank preserved",passed)
