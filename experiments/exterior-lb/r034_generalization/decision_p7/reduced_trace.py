"""Produce or verify the trace for the reduced triple core."""
import argparse
import lzma
from pathlib import Path
from patch_trace import cnf,produce,check

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--library')
    args=ap.parse_args()
    k=3898686
    clauses=cnf(k,Path('reduced-3898686.json'))
    path=Path('reduced-3898686.trace.xz')
    if args.library:
        raw=path.with_suffix('')
        produce(args.library,clauses,raw)
        path.write_bytes(lzma.compress(raw.read_bytes(),preset=3))
        raw.unlink()
    with lzma.open(path,'rt') as f:
        originals,derived=check(clauses,f)
    print('K',k,'CNF clauses',len(clauses),'originals',originals,'derived',derived,'empty clause verified')

if __name__=='__main__': main()
