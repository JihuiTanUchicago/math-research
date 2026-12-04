"""Certify impossible one-column extensions on Boolean subcubes."""
import ast
from pathlib import Path
from column_extension import prepare
from check_coordinate_cover import input_forms

def basis(rows):
    pivots = {}
    for x in rows:
        while x:
            h = x.bit_length() - 1
            if h not in pivots:
                pivots[h] = x
                break
            x ^= pivots[h]
    return pivots

def reduce_word(x, pivots):
    for h in sorted(pivots, reverse=True):
        if x >> h & 1:
            x ^= pivots[h]
    return x

def prove(positions, new):
    kept = sorted(set(range(9, 23)) - set(positions))
    m, kernel, constant, rhs, pencils = prepare(input_forms(), kept, new)
    n = len(kernel)
    def visit(coords, offsets):
        allowed = constant + offsets[:n] + [p[i] for p in pencils[:n] for i in coords]
        pivots = basis(allowed)
        def join(residuals):
            return sum(reduce_word(x, pivots) << (2*m*b) for b,x in enumerate(residuals))
        vectors = [join(p[i] for p in pencils[n:]) for i in coords]
        wanted = join(x ^ y for x,y in zip(rhs, offsets[n:]))
        if reduce_word(wanted, basis(vectors)):
            return 1, 0
        if not coords:
            raise ValueError('feasible column')
        bit, rest = coords[0], coords[1:]
        a,d = visit(rest, offsets)
        b,e = visit(rest, [x ^ p[bit] for x,p in zip(offsets, pencils)])
        return a+b, 1+max(d,e)
    # Fix bits of both rows of each factor consecutively.
    order = [i + 10*r for i in range(10) for r in range(2)]
    return visit(order, [0]*len(pencils))

if __name__ == '__main__':
    for line in Path('column-first-check.log').read_text().splitlines():
        if line.endswith('feasible 0'):
            label, suffix = line.split(' restored ')
            s, v = ast.literal_eval(label), int(suffix.split()[0])
            print(s, 'vertex', v, 'certified leaves and depth', prove(s, v), flush=True)
