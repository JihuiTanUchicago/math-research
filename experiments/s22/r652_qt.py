# Asymptotic subrank Q~ = 2^{max_P min_f H(P_f)} (tight supports) of odd-cycle tensors C_{2k+1}:
# Q(T) <= Q~(T), so Q~ < k+1 would prove Q(C_{2k+1}) = k = alpha.
import numpy as np, cvxpy as cp, io, contextlib, sys
src=open('r645_cyc.py').read()
exec('def cycle_cells'+src.split('def cycle_cells')[1].split('for comps in')[0])
def qtilde(H):
    p=cp.Variable(len(H),nonneg=True); t=cp.Variable(); cons=[cp.sum(p)==1]
    for f in range(3):
        vals=sorted(set(e[f] for e in H)); idx={v:i for i,v in enumerate(vals)}
        M=np.zeros((len(vals),len(H)))
        for r,e in enumerate(H): M[idx[e[f]],r]=1
        cons.append(cp.sum(cp.entr(M@p))/np.log(2)>=t)
    cp.Problem(cp.Maximize(t),cons).solve()
    return 2**t.value
for L in [3,5,7,9,11,13,21]:
    H,d=tensor([L]); print(f"C{L}: alpha={L//2}, Q~={qtilde(H):.4f}, sr={L//2+1}",flush=True)
for comps in [[3,3],[5,3],[5,5]]:
    H,d=tensor(comps); print(f"{comps}: alpha={sum(L//2 for L in comps)}, Q~={qtilde(H):.4f}",flush=True)
