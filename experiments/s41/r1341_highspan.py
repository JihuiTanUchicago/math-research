# Vertex-span spectrum c_v via the clique-size profile: a-bar(i) = sum_v c_v [i]_v/[n]_v, so c_v [k]_v/[n]_v = C(k, v) Delta^v a-bar(0).
# For monotone m and nested planting, the per-sample profile is 1{i >= tau}; a-bar = CDF of tau (first planted size where m = 1).
# Compare CLIQUE_s = [contains K_s] (s near the clique number) with a polynomial-size monotone circuit of similar density
# (triangle-count threshold at the median). D_v = C(k, v) Delta^v a-bar(0) at k = n (all planted sizes), v = 2..n.
import numpy as np, sys, math, itertools
n=int(sys.argv[1]); S=int(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); p=0.5
def has_clique(adj,s):
    # adj: list of neighbour bitmasks; branch and bound
    def rec(cand,size):
        if size==s: return True
        while cand:
            if bin(cand).count('1')+size<s: return False
            v=cand.bit_length()-1; cand&=~(1<<v)
            if rec(cand&adj[v],size+1): return True
        return False
    return rec((1<<n)-1,0)
def tri(A): return int(np.trace(A@A@A))//6
# choose s with Pr[K_s] closest to 1/2 and the triangle median, by a pilot
pil=[]
for _ in range(300):
    U=np.triu(rng.random((n,n))<p,1); A=(U|U.T).astype(int); pil.append(A)
pr={s:np.mean([has_clique([int(''.join(map(str,row[::-1])),2) for row in A],s) for A in pil]) for s in range(3,n)}
s=min(pr,key=lambda x:abs(pr[x]-0.5)); theta=np.median([tri(A) for A in pil])
tauC=np.zeros(S,int); tauT=np.zeros(S,int)
for t in range(S):
    U=np.triu(rng.random((n,n))<p,1); A=(U|U.T).astype(int); order=rng.permutation(n)
    tc=tt=None
    for i in range(n+1):
        if i>=2:
            x=order[i-1]; A[x,order[:i-1]]=1; A[order[:i-1],x]=1
        if tc is None and has_clique([int(''.join(map(str,row[::-1])),2) for row in A],s): tc=i
        if tt is None and tri(A)>=theta: tt=i
        if tc is not None and tt is not None: break
    tauC[t]=tc; tauT[t]=tt
def spectrum(tau):
    F=np.array([np.mean(tau<=i) for i in range(n+1)])
    D=[math.comb(n,v)*sum((-1)**(v-j)*math.comb(v,j)*F[j] for j in range(v+1)) for v in range(n+1)]
    return F,D
print(f"n={n} S={S} p={p}: CLIQUE_s with s={s} (Pr={pr[s]:.3f}); triangle threshold theta={theta}")
for name,tau in [("CLIQUE_s",tauC),("triangles",tauT)]:
    F,D=spectrum(tau)
    print(f"  {name}: a-bar(0)={F[0]:.3f}, tau distribution (i: Pr[tau = i]) = "+", ".join(f"{i}:{np.mean(tau==i):.3f}" for i in range(n+1) if np.mean(tau==i)>0))
    print(f"     D_v = C(n,v) Delta^v a-bar(0), v=2..{n}: "+" ".join(f"{d:+.2g}" for d in D[2:]))
