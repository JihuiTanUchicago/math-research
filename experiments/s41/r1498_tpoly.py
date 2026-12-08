import sys
sys.path.insert(0,'experiments/s41')
from r1498_girth5 import girth5_graph
for n,seed in ((12,3),(14,0),(16,0)):
    adj=girth5_graph(n,4,seed); E=[(u,v) for u in adj for v in adj[u] if u<v]; nE=len(E)
    Em=[(1<<u)|(1<<v) for u,v in E]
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
    J=n//2+1; c=[[0]*(n+1) for _ in range(J+1)]
    for mask in range(1<<n):
        s=bin(mask).count('1'); R=rank([i for i in range(n) if mask>>i&1]); e=sum(1 for x in Em if mask&x==x)
        for j in range(1,J+1):
            if R>=2*j and s<=n: c[j][s]+=nE-e
            if R>=2*j+2:
                if s-1>=0: c[j][s-1]-=2*e
                if s-2>=0: c[j][s-2]-=e
    for j in range(1,J+1):
        neg=[(m,c[j][m]) for m in range(n+1) if c[j][m]<0]
        if not any(c[j]): continue
        mn=min(sum(c[j][m]*t**m for m in range(n+1)) for t in [k/200 for k in range(1,4001)])
        print("n=%d seed=%d j=%d negative coefficients %s; min over t in (0,20] of sum c t^m = %.4f"%(n,seed,j,neg,mn))
