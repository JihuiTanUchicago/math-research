"""Round 1499: pivot recursion on girth-5 graphs. For pivot edge e with Schur complement B_e, the recursion needs
   sum_e w_e [q^2 P(X_Be >= j-1) + (1-q^2) P(X_Be >= j)] <= P(X_A >= j) for all j (X = rank/2 of a q-random principal
   submatrix). Deficit = max_j (lhs - rhs). Weightings: uniform, best single pivot, w_e ~ 1/((d_u-1)(d_v-1)+1),
   and uniform over edges with minimal (d_u-1)(d_v-1)."""
import sys, io, contextlib
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import sub_rank, schur
    from r1465_interp import hist
    from r1467_recur import tails
from r1498_girth5 import girth5_graph
qs=[0.02,0.05,0.1,0.2,0.3,0.5,0.8]
def to_rows(adj,n): return [sum(1<<y for y in adj[x]) for x in range(n)]
for n,seed in ((12,3),(14,0),(16,0)):
    adj=girth5_graph(n,4,seed); a=to_rows(adj,n); deg=[len(adj[x]) for x in range(n)]
    E=[(u,v) for u in range(n) for v in range(u+1,n) if a[u]>>v&1]; R=sub_rank(a,list(range(n)))//2
    HA=hist(a); HB=[]
    for (u,v) in E:
        b,_=schur(a,u,v); HB.append((hist(b) if b else {(0,0):1}, len(b)))
    key=[(deg[u]-1)*(deg[v]-1) for u,v in E]; kmin=min(key)
    W={"uniform":[1.0]*len(E),"inverse":[1.0/(k+1) for k in key],"minimal":[1.0 if k==kmin else 0.0 for k in key]}
    print("n=%d seed=%d edges=%d rank=%d keys (d_u-1)(d_v-1) range %d..%d"%(n,seed,len(E),2*R,kmin,max(key)))
    for q in qs:
        tA=tails(HA,n,q,R); per=[]
        for H,nb in HB:
            tB=tails(H,nb,q,R)+[0.0]
            per.append([q*q*tB[j-1]+(1-q*q)*tB[j] for j in range(1,R+1)])
        out=[]
        for name,w in W.items():
            s=sum(w); d=max(sum(w[e]*per[e][j-1] for e in range(len(E)))/s - tA[j] for j in range(1,R+1)); out.append("%s %+.2e"%(name,d))
        best=min(max(per[e][j-1]-tA[j] for j in range(1,R+1)) for e in range(len(E)))
        out.append("best single %+.2e"%best)
        print("  q=%.2f: "%q+"; ".join(out))
