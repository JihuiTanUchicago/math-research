# Round 1209: square-order hosts. F_q, q = r^2 (r odd prime), realised as F_r[t]/(t^2 - c), c a non-residue mod r.
# d | (r + 1), so F_r^* lies in the d-th powers C_0; host H = Cay(F_q, F_q^* minus C_j) for j != 0 (so the lines a F_r with
# a in classes != j are cliques of size r, plus their translates). Computes clique number (symmetry breaking via the
# d-th powers fixing 0), saturation for the omitted class, codegree and rooted-edge margins.
import networkx as nx, itertools, time, signal
class TO(Exception): pass
def hnd(s,f): raise TO()
signal.signal(signal.SIGALRM,hnd)
def field(r):
    c=next(x for x in range(2,r) if pow(x,(r-1)//2,r)==r-1)
    els=[(a,b) for a in range(r) for b in range(r)]; idx={e:i for i,e in enumerate(els)}
    def mul(u,v): return ((u[0]*v[0]+c*u[1]*v[1])%r,(u[0]*v[1]+u[1]*v[0])%r)
    def add(u,v): return ((u[0]+v[0])%r,(u[1]+v[1])%r)
    q=r*r
    for g in els[1:]:
        x=(1,0); seen=set()
        for _ in range(q-1):
            x=mul(x,g); seen.add(x)
        if len(seen)==q-1: break
    pw=[(1,0)]
    for _ in range(q-2): pw.append(mul(pw[-1],g))
    logs={e:i for i,e in enumerate(pw)}
    return els,idx,mul,add,pw,logs
out=[]; t0=time.time()
for r,ds in [(5,[3,6]),(7,[4,8]),(11,[3,4,6]),(13,[7])]:
    els,idx,mul,add,pw,logs=field(r); q=r*r
    for d in ds:
        for j in [1, d//2]:
            if time.time()-t0>480: break
            cls=lambda e: logs[e]%d
            S={e for e in els if e!=(0,0) and cls(e)!=j}
            G=nx.Graph(); G.add_nodes_from(range(q))
            for u in els:
                for s in S: G.add_edge(idx[u],idx[add(u,s)])
            N0=set(G[0]); reps=[idx[pw[c]] for c in range(d)]
            signal.alarm(int(max(5,min(100,480-(time.time()-t0)))))
            try:
                w=0
                for c in range(d):
                    if c==j: continue
                    cn=N0&set(G[reps[c]]); cq,_=nx.max_weight_clique(G.subgraph(cn),weight=None); w=max(w,len(cq)+2)
                k=w+1; jn=reps[j]; cn=N0&set(G[jn]); cq,_=nx.max_weight_clique(G.subgraph(cn),weight=None)
                sat=len(cq)>=k-2
                cod=lambda x: len(N0&set(G[x]))
                def edg(x):
                    C=N0&set(G[x]); return sum(1 for a,b in itertools.combinations(C,2) if G.has_edge(a,b))
                m1=max(cod(reps[c]) for c in range(d) if c!=j)-cod(jn); m2=max(edg(reps[c]) for c in range(d) if c!=j)-edg(jn)
                signal.alarm(0)
                out.append(f"q={q} (r={r}) d={d} omit class {j}: |S|={len(S)}, w={w}, k={k}, r=sqrt(q)={r}, saturated={sat}, codegree margin {m1}, rooted-edge margin {m2}")
            except TO:
                out.append(f"q={q} d={d} omit {j}: timeout")
            print(out[-1],flush=True)
open('experiments/s41/r1209_out.txt','w').write("\n".join(out)+"\n")
