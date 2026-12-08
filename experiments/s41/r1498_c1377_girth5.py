import sys
sys.path.insert(0,'experiments/s41')
from r1498_girth5 import girth5_graph
def analyse(n,adj):
    E=[(u,v) for u in adj for v in adj[u] if u<v]
    def rank(S):
        rows=[sum(1<<i for i,y in enumerate(S) if y in adj[x]) for x in S]; r=0
        for bit in range(len(S)):
            p=next((i for i in range(r,len(rows)) if rows[i]>>bit&1),None)
            if p is None: continue
            rows[r],rows[p]=rows[p],rows[r]
            for i in range(len(rows)):
                if i!=r and rows[i]>>bit&1: rows[i]^=rows[r]
            r+=1
        return r
    R=[rank([i for i in range(n) if m>>i&1]) for m in range(1<<n)]
    pc=[bin(i).count('1') for i in range(1<<n)]
    # f(q) = sum_m q^|m| (1-q)^(n-|m|) 2^(-R/2): group by (size, rank)
    H={}
    for m in range(1<<n): H[(pc[m],R[m])]=H.get((pc[m],R[m]),0)+1
    worst=-1e9
    for i in range(1,1001):
        q=i/1000; f=sum(c*q**k*(1-q)**(n-k)*2**(-r/2) for (k,r),c in H.items()); b=(1-q*q/2)**(R[-1]/2)
        worst=max(worst,f/b)
    Nb=sum((len(adj[u])-1)*(len(adj[v])-1) for u,v in E); P1=sum(len(adj[v])*(len(adj[v])-1) for v in adj)
    return len(E),R[-1],P1-Nb,worst
for n,seed in ((12,3),(14,0),(14,1),(15,2),(16,0)):
    adj=girth5_graph(n,4,seed); m,rk,c12,w=analyse(n,adj)
    print("n=%d seed=%d edges=%d rank=%d c(1,2)=P1-Nbad=%d  max_q f/bound=%.6f"%(n,seed,m,rk,c12,w))
