# Round 1210: bitset branch-and-bound maximum clique (greedy colouring bound, Tomita-style) for cyclotomic hosts
# H = Cay(Z_p, Z_p^* minus one class of d-th powers), p prime with (p-1)/d even (so -1 is a d-th power), d in {4, 6}.
# Clique number via symmetry breaking (w = 2 + max over class representatives x of omega(N(0) cap N(x))), saturation of the
# omitted class (omega(N(0) cap N(j)) >= k - 2), codegree and rooted-edge margins. Time budget per prime.
import time, signal
from sympy import primerange, primitive_root
class TO(Exception): pass
def hnd(s,f): raise TO()
signal.signal(signal.SIGALRM,hnd)
def maxclique(adj, cand):
    best=[0]
    def colour(P):
        order=[]; bounds=[]; c=0; Q=P
        while Q:
            c+=1; R=Q
            while R:
                v=(R & -R).bit_length()-1; R&=~adj[v]; R&=~(1<<v); Q&=~(1<<v); order.append(v); bounds.append(c)
        return order,bounds
    def expand(R_size,P):
        order,bounds=colour(P)
        for i in range(len(order)-1,-1,-1):
            if R_size+bounds[i]<=best[0]: return
            v=order[i]; NP=P&adj[v]
            if NP: expand(R_size+1,NP)
            elif R_size+1>best[0]: best[0]=R_size+1
            P&=~(1<<v)
    expand(0,cand); return best[0]
out=[]; t0=time.time()
for p in primerange(37,320):
    for d in (4,6):
        if (p-1)%d or ((p-1)//d)%2: continue
        if time.time()-t0>500: break
        g=primitive_root(p); cls=[set((pow(g,c,p)*pow(g,d*i,p))%p for i in range((p-1)//d)) for c in range(d)]
        S=set(range(1,p))-cls[0]
        adj=[0]*p
        for x in range(p):
            m=0
            for s in S: m|=1<<((x+s)%p)
            adj[x]=m
        N0=adj[0]
        signal.alarm(int(max(3,min(40,500-(time.time()-t0)))))
        try:
            w=2+max(maxclique(adj,N0&adj[min(cls[c])]) for c in range(1,d))
            k=w+1; j=min(cls[0]); ws=maxclique(adj,N0&adj[j]); sat=ws>=k-2
            cod=lambda x: bin(N0&adj[x]).count('1')
            def edg(x):
                C=N0&adj[x]; tot=0; Q=C
                while Q:
                    v=(Q&-Q).bit_length()-1; Q&=Q-1; tot+=bin(adj[v]&Q).count('1')
                return tot
            m1=max(cod(min(cls[c])) for c in range(1,d))-cod(j); m2=max(edg(min(cls[c])) for c in range(1,d))-edg(j)
            signal.alarm(0)
            out.append(f"p={p} d={d}: w={w} k={k} 2sqrt(p)={2*p**0.5:.1f} saturated={sat} codegree margin {m1} rooted-edge margin {m2}")
        except TO:
            out.append(f"p={p} d={d}: timeout")
        print(out[-1],flush=True)
open('experiments/s41/r1210_out.txt','w').write("\n".join(out)+"\n")
