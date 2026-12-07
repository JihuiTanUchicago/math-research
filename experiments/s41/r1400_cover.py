# Clique-detecting circuit m = OR over Q sampled 4-sets S of K4(S) (AND chains of 6 edges), n = 16, k = 4, threshold density.
# Approximation (l = 3, discard at AND gates, no plucking): each chain's approximator is exact after its first AND gate (K3 then
# AND of remaining edges = K4) and 0 from the second gate on, so the only erring step of chain j turns K4(S_j) into 0; A~ = 0.
# Under the telescoping (chains in order), D_j(G) = [j = jmax(G)], jmax = largest index of a complete sampled 4-set.
# Measure: adv(m) = E[c_0] (c_S = 0); switches of c; distinct switching pairs Pi_2 = {uv : jmax(N+uv) != jmax(N)};
# per-gate pair counts (sum over j); distinct switching 4-sets Pi_4 (each sampled S with K4(N+E(S)) changing jmax: all S with
# index > jmax(N) plus those changing it), and the PIVG weights [k]_a/[n]_a.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1400)
n=16; k=4; p=n**(-2/(k-1)); M=int(sys.argv[1])
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
all4=list(itertools.combinations(range(n),4))
w2=k*(k-1)/(n*(n-1)); w4=math.perm(k,4)/math.perm(n,4)
print(f"n={n} k={k} p={p:.4f} C(n,4)={len(all4)} M={M}")
for Q in (20,100,400,len(all4)):
    idx=rng.choice(len(all4),Q,replace=False); S=[all4[i] for i in idx]
    SE=np.array([[eid[e] for e in itertools.combinations(s,2)] for s in S])   # Q x 6
    pair_in=np.zeros((Q,len(E)),bool)
    for j in range(Q): pair_in[j,SE[j]]=True
    advsum=0; sw=np.zeros(4); pi2=0; per_gate2=0; pi4=0
    for _ in range(M):
        G=rng.random(len(E))<p
        miss=(~G[SE]).sum(1)                       # missing edges per sampled set
        comp=np.nonzero(miss==0)[0]; jN=comp.max() if len(comp) else -1
        # planted K
        K=sorted(rng.choice(n,k,replace=False)); GY=G.copy()
        for e in itertools.combinations(K,2): GY[eid[e]]=True
        missY=(~GY[SE]).sum(1); compY=np.nonzero(missY==0)[0]; jY=compY.max() if len(compY) else -1
        advsum+=int(jY>=0)-int(jN>=0)
        # c_i = m_i(Y) - m_i(N), m_i = [jmax > i-th killed index]: c switches at jN and at jY
        s=(1 if jY!=jN and jY>=0 else 0)+(1 if jN>=0 and jY!=jN else 0)
        sw[min(s,3)]+=1
        # switching pairs: absent uv whose addition completes some set with index > jN
        absent=np.nonzero(~G)[0]
        cand=np.nonzero((miss==1))[0]
        cand=cand[cand>jN]
        if len(cand):
            mp=set()
            for j in cand:
                for e in SE[j]:
                    if not G[e]: mp.add(e)
            pi2+=len(mp); per_gate2+=2*len(mp)
        pi4+=int((np.arange(Q)>jN).sum())   # every later set S switches when E(S) is added
    adv=advsum/M
    print(f"  Q={Q:5d}: adv(m)={adv:.4f}  switches dist={np.round(sw/M,4)}  E|Pi_2|={pi2/M:.3f} (sum over gates {per_gate2/M:.3f})  "
          f"PIVG pair part={w2*pi2/M:.4f}  E|Pi_4|={pi4/M:.1f}  4-set part={w4*pi4/M:.4f}  covered fraction Q/C(n,4)={Q/len(all4):.4f}")
