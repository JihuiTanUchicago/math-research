# Round 1223: the small-blob witness SBW (C1222) on random Cayley hosts Cay(Z_N, A), A symmetric, density 1/2.
# (1) omega(H) = 1 + omega(N(0)) (vertex-transitive); (2) saturation: for each non-edge difference s (1 <= s <= N/2,
# s not in A) the clique number of N(0) cap N(s); the planted pair 0 s creates a clique of size omega(H) + 1 iff
# omega(N(0) cap N(s)) >= omega(H) - 1; (3) orbital constants of the codegree (P3) and of K4 - e:
# C = mean over non-edge differences / mean over edge differences; spread (max/min over s).
import numpy as np, time, sys
exec(open('experiments/s41/r1210_bitset_scan.py').read().split('out=[]')[0].split('def maxclique')[0].replace('from sympy import primerange, primitive_root',''))
src=open('experiments/s41/r1210_bitset_scan.py').read()
i0=src.index('def maxclique'); i1=src.index('out=[]')
exec(src[i0:i1])
rng=np.random.default_rng(1223)
out=[]
for N in (101,151,211,307,401):
    for rep in range(2):
        half=rng.random(N//2+1)<0.5
        A=set()
        for s in range(1,N//2+1):
            if half[s]: A.add(s); A.add(N-s)
        adj=[0]*N
        for x in range(N):
            mm=0
            for s in A: mm|=1<<((x+s)%N)
            adj[x]=mm
        Am=np.zeros((N,N),dtype=np.int64)
        for x in range(N):
            for s in A: Am[x,(x+s)%N]=1
        t0=time.time()
        om=1+maxclique(adj,adj[0])
        nonedge=[s for s in range(1,N//2+1) if s not in A]; edge=[s for s in range(1,N//2+1) if s in A]
        cs=[]
        for s in nonedge:
            cs.append(maxclique(adj,adj[0]&adj[s]))
        cs=np.array(cs)
        sat=np.mean(cs>=om-1)
        cod=(Am@Am)[0]
        e_in=lambda s: Am[np.ix_(np.flatnonzero(Am[0]*Am[s]),np.flatnonzero(Am[0]*Am[s]))].sum()/2
        C3=np.mean([cod[s] for s in nonedge])/np.mean([cod[s] for s in edge])
        k4n=[e_in(s) for s in nonedge]; k4e=[e_in(s) for s in edge]
        C4=np.mean(k4n)/np.mean(k4e)
        line=(f"N={N} rep={rep} |A|={len(A)} omega(H)={om}: non-edge differences {len(nonedge)}, saturated fraction "
              f"(omega(N(0)&N(s)) >= omega-1) = {sat:.3f}; distribution of omega(N(0)&N(s)): "
              f"{dict(zip(*np.unique(cs,return_counts=True)))}; C_P3={C3:.4f} (codeg range non-edge {min(cod[s] for s in nonedge)}-{max(cod[s] for s in nonedge)}, "
              f"edge {min(cod[s] for s in edge)}-{max(cod[s] for s in edge)}); C_K4-e={C4:.4f}; time {time.time()-t0:.1f}s")
        out.append(line); print(line,flush=True)
open('experiments/s41/r1223_out.txt','w').write("\n".join(out)+"\n")
