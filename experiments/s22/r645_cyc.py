# Degree-2 cell graphs that are disjoint unions of paths and cycles: Q (F2, SAT) vs nu_ind = sum alpha.
# Paths and even cycles: Q <= sr = slice covering = |V| - nu(Gamma) = alpha (proved, R137). Odd cycles: test.
import itertools, sys
exec(open('r572_subrank.py').read().split('tests = {')[0])
def cycle_cells(L, off):
    # edges e_i = (i, i+1 mod L) with colours: proper colouring of C_L using colours 0,1,2
    cols=[i%2 for i in range(L)]
    if L%2: cols[-1]=2
    cells=[]
    for i in range(L):
        c=[('p',off,i,f) for f in range(3)]
        c[cols[i]]=('e',off,i); c[cols[(i-1)%L]]=('e',off,(i-1)%L)
        cells.append(tuple(c))
    return cells
def tensor(comps):
    cells=[]
    for k,L in enumerate(comps): cells+=cycle_cells(L,k)
    maps=[{v:i for i,v in enumerate(sorted({c[f] for c in cells},key=str))} for f in range(3)]
    return [tuple(maps[f][c[f]] for f in range(3)) for c in cells],[len(m) for m in maps]
for comps in [[5],[7],[3,3],[3,3,3],[5,3],[5,5]]:
    H,dims=tensor(comps); a=sum(L//2 for L in comps)
    print(comps,"alpha",a,"Q>=alpha",subrank_ge(dims,H,a),"Q>=alpha+1",subrank_ge(dims,H,a+1),flush=True)
