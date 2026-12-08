"""Round 1501: best k-step q^2 coefficient |E| - k - |E(C)| (Lemma EXPAND, R543) over pivot sequences, for greedy
   girth-5 graphs of maximum degree D. k = 1, 2 exhaustive; k = 3 by beam search (best 30 pairs extended)."""
import sys
sys.path.insert(0,'experiments/s41')
from r1498_girth5 import girth5_graph
def schur(a,u,v):
    # a: dict vertex -> neighbour set; pivot on edge uv
    Nu=a[u]-{v}; Nv=a[v]-{u}; b={x:set(a[x])-{u,v} for x in a if x not in (u,v)}
    for i in Nu:
        for k in Nv:
            if i==k: continue
            if k in b[i]: b[i].discard(k); b[k].discard(i)
            else: b[i].add(k); b[k].add(i)
    return b
def ne(a): return sum(len(s) for s in a.values())//2
def edges(a): return [(x,y) for x in a for y in a[x] if x<y]
res=[]
for D in (4,5,6,7):
    for n in (24,32,40):
        a=girth5_graph(n,D,0); a={x:set(a[x]) for x in a}; E=ne(a)
        degs=sorted(len(a[x]) for x in a)
        one=[(E-1-ne(schur(a,u,v)),(u,v)) for u,v in edges(a)]; best1=max(one)[0]
        two=[]
        for _,(u,v) in one:
            b=schur(a,u,v)
            for x,y in edges(b): two.append((E-2-ne(schur(b,x,y)),(u,v,x,y)))
        two.sort(reverse=True); best2=two[0][0]
        best3=-10**9
        for _,(u,v,x,y) in two[:30]:
            c=schur(schur(a,u,v),x,y)
            for s,t in edges(c): best3=max(best3,E-3-ne(schur(c,s,t)))
        print("D=%d n=%d edges=%d degree range %d..%d: best q^2 coefficient k=1 %d, k=2 %d, k=3 (beam) %d"%(D,n,E,degs[0],degs[-1],best1,best2,best3),flush=True)
