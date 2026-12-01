"""Identify the calibrated solver output with the literal LB39 construction."""
import ast
from pathlib import Path
import sys
from incidence import coordinate_maps
from verify import verify


def check(log):
    assert verify(log,2)==14
    data=Path(log).read_text().split("Verified SAT witness: ")[1]
    witness=ast.literal_eval(data)
    pure={m for pair in witness for factor in pair for m in factor if m&3==0}
    assert len(pure)==14
    # Build the literal seven products before coordinate relabeling.
    def y(i): return 2+i%7
    def z(i): return 9+i%7
    def w(i): return 16+i%7
    literal=[([(y(b),w(2*b)),(0,z(b+4)),(1,y(b-4))],
              [(w(2*b),z(b+4)),(0,z(b)),(1,y(b))]) for b in range(7)]
    def normalized(pairs):
        return sorted(tuple(sorted(tuple(sorted(side)) for side in pair)) for pair in pairs)
    for m in coordinate_maps(2):
        changed=[[[(1<<m[a])|(1<<m[b]) for a,b in side] for side in pair] for pair in literal]
        if normalized(changed)==normalized(witness):
            print("LB39 factor-by-factor equality up to pair swaps and permutation; pure columns",len(pure))
            print("coordinate permutation",m)
            return
    raise AssertionError("calibration differs from the LB39 orbit")


if __name__=="__main__":
    check(sys.argv[1])
