# Round 811: point counts |V(F_p)| of V = {(x,y): T(x,y,.) = 0} for the 10 d = 5 types (x on the group leg, y on the
# b-leg), to estimate dim V and hence the geometric rank GR = n_x + n_y - dim V. Also with the roles of legs swapped.
import itertools, ast, sys, math
import numpy as np
def rank_mod(M, p):
    M = [list(r) for r in M]; rk = 0; rows = len(M); cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(rk, rows) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p - 2, p)
        M[rk] = [v * inv % p for v in M[rk]]
        for i in range(rows):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
if __name__ == '__main__':
  pass
types = [] if __name__ != '__main__' else [ast.literal_eval(l) for l in open('r807_types.txt') if l.strip()]
for k, H in enumerate(types, 1):
    res = []
    for perm in [(0, 1, 2), (1, 0, 2), (0, 2, 1), (2, 0, 1), (1, 2, 0), (2, 1, 0)]:
        cells = [tuple(c[i] for i in perm) for c in H]
        nx = max(c[0] for c in cells) + 1; ny = max(c[1] for c in cells) + 1; nz = max(c[2] for c in cells) + 1
        row = []
        for p in (2, 3, 5):
            tot = 0
            for x in itertools.product(range(p), repeat=nx):
                M = [[0] * ny for _ in range(nz)]
                for (a, b, c) in cells: M[c][b] = (M[c][b] + x[a]) % p
                tot += p ** (ny - rank_mod(M, p))
            row.append(round(math.log(tot, p), 2))
        res.append((perm, nx + ny, row))
    print('type', k, res, flush=True)
