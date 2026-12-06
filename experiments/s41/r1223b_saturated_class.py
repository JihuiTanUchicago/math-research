# Round 1223b: SBW' = planted pair restricted to SATURATED non-edge differences s (omega(N(0) & N(s)) >= omega(H) - 1).
# For each random Cayley host (density 1/2) report the saturated differences and their rooted pattern ratios against the
# edge-difference average: codegree (P3) and edges inside the common neighbourhood (K4 - e).
import numpy as np, time
src=open('experiments/s41/r1210_bitset_scan.py').read(); exec(src[src.index('def maxclique'):src.index('out=[]')])
rng=np.random.default_rng(12231); out=[]; t0=time.time()
for N in (211,251,307,353,401,449):
    for rep in range(4):
        if time.time()-t0>480: break
        half=rng.random(N//2+1)<0.5; A=set()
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
        om=1+maxclique(adj,adj[0])
        nonedge=[s for s in range(1,N//2+1) if s not in A]; edge=[s for s in range(1,N//2+1) if s in A]
        cod=(Am@Am)[0]
        def ein(s):
            idx=np.flatnonzero(Am[0]*Am[s]); return Am[np.ix_(idx,idx)].sum()/2
        sat=[s for s in nonedge if maxclique(adj,adj[0]&adj[s])>=om-1]
        me3=np.mean([cod[s] for s in edge]); me4=np.mean([ein(s) for s in edge])
        r3=[cod[s]/me3 for s in sat]; r4=[ein(s)/me4 for s in sat]
        line=(f"N={N} rep={rep} omega={om}: saturated differences {len(sat)}/{len(nonedge)}; "
              + (f"codeg ratio {min(r3):.3f}-{max(r3):.3f}, K4-e ratio {min(r4):.3f}-{max(r4):.3f}" if sat else "none"))
        out.append(line); print(line,flush=True)
open('experiments/s41/r1223b_out.txt','w').write("\n".join(out)+"\n")
