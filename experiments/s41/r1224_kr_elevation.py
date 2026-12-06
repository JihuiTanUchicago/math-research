# Round 1224: does the elevation of saturated differences grow with r? For random Cayley hosts (density 1/2) compute,
# for saturated non-edge differences s and for edge differences, the number of K_r (r = 2, 3, 4) inside N(0) cap N(s);
# report ratio = count at saturated s / mean over edge differences, and the same for all non-edge differences (uniform).
import numpy as np, time, itertools
src=open('experiments/s41/r1210_bitset_scan.py').read(); exec(src[src.index('def maxclique'):src.index('out=[]')])
def kr_counts(adj,cand,rmax=4):
    # counts of K_2..K_rmax inside the vertex set cand (bitset), by ordered extension
    cnt=[0]*(rmax+1)
    def rec(P,depth):
        while P:
            v=(P & -P).bit_length()-1; P&=~(1<<v)
            cnt[depth+1]+=1
            if depth+1<rmax: rec(P&adj[v],depth+1)
    rec(cand,0); return cnt
rng=np.random.default_rng(12240); out=[]; t0=time.time()
agg={r:[] for r in (2,3,4)}; aggu={r:[] for r in (2,3,4)}
for N in (211,251,307,353,401):
    for rep in range(4):
        if time.time()-t0>470: break
        half=rng.random(N//2+1)<0.5; A=set()
        for s in range(1,N//2+1):
            if half[s]: A.add(s); A.add(N-s)
        adj=[0]*N
        for x in range(N):
            mm=0
            for s in A: mm|=1<<((x+s)%N)
            adj[x]=mm
        om=1+maxclique(adj,adj[0])
        nonedge=[s for s in range(1,N//2+1) if s not in A]; edge=[s for s in range(1,N//2+1) if s in A]
        ce={s:kr_counts(adj,adj[0]&adj[s]) for s in edge}; cn={s:kr_counts(adj,adj[0]&adj[s]) for s in nonedge}
        sat=[s for s in nonedge if maxclique(adj,adj[0]&adj[s])>=om-1]
        me={r:np.mean([ce[s][r] for s in edge]) for r in (2,3,4)}
        mu={r:np.mean([cn[s][r] for s in nonedge])/me[r] for r in (2,3,4)}
        for r in (2,3,4): aggu[r].append(mu[r])
        if sat:
            ms={r:np.mean([cn[s][r] for s in sat])/me[r] for r in (2,3,4)}
            for r in (2,3,4): agg[r].append(ms[r])
            line=f"N={N} rep={rep} omega={om} sat={len(sat)}: mean saturated ratio K2 {ms[2]:.3f} K3 {ms[3]:.3f} K4 {ms[4]:.3f}; uniform non-edge ratio K2 {mu[2]:.3f} K3 {mu[3]:.3f} K4 {mu[4]:.3f}"
        else:
            line=f"N={N} rep={rep} omega={om} sat=0; uniform non-edge ratio K2 {mu[2]:.3f} K3 {mu[3]:.3f} K4 {mu[4]:.3f}"
        out.append(line); print(line,flush=True)
summ="SUMMARY over hosts with saturated differences: geometric mean of mean saturated ratio: "+", ".join(f"K{r} {np.exp(np.mean(np.log(agg[r]))):.3f}" for r in (2,3,4))+"; uniform: "+", ".join(f"K{r} {np.exp(np.mean(np.log(aggu[r]))):.3f}" for r in (2,3,4))
out.append(summ); print(summ)
open('experiments/s41/r1224_out.txt','w').write("\n".join(out)+"\n")
