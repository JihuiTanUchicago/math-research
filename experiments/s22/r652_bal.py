# Odd cycles with other proper 3-edge-colourings: Q~ vs k+1.
import numpy as np, cvxpy as cp, itertools, sys
exec('def qtilde'+open('r652_qt.py').read().split('def qtilde')[1].split('for L in')[0])
def cells_from_cols(cols):
    L=len(cols); cells=[]
    for i in range(L):
        c=[('p',i,f) for f in range(3)]
        c[cols[i]]=('e',i); c[cols[(i-1)%L]]=('e',(i-1)%L)
        cells.append(tuple(c))
    return cells
def proper(cols): return all(cols[i]!=cols[(i+1)%len(cols)] for i in range(len(cols)))
for L in [5,7,9,11]:
    seen=set()
    for cols in itertools.product(range(3),repeat=L):
        if not proper(cols) or cols[0]!=0: continue
        key=tuple(sorted([cols.count(f) for f in range(3)]))
        if key in seen: continue
        seen.add(key)
        q=qtilde(cells_from_cols(cols)); k=L//2
        print(f"C{L} colour counts {key}: Q~={q:.4f} vs k+1={k+1} {'<' if q<k+1-1e-6 else '>='}",flush=True)
