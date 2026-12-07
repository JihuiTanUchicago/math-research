# Round 1402: cross-gate overlap of switching sets in a circuit with shared subclique gates.
# Gate V (s-set, AND of its C(s,2) edges) is off in X; a planted clique on K switches it iff
# M(V) = endpoints of the missing edges of V is contained in K. Switching set size a = |M(V)|.
# For each level s in {3,4,k} and each a, compare the per-gate sum sum_V [k]_a/[n]_a with the
# distinct-set mass |Pi_a| [k]_a/[n]_a (|Pi_a| = number of distinct M(V)), and frac_a = |Pi_a|/C(n,a).
import itertools, random, math, sys
from math import comb
def falling(x,a):
    r=1
    for i in range(a): r*=x-i
    return r
def run(n,k,trials,seed=1):
    p=comb(n,k)**(-1/comb(k,2))
    rnd=random.Random(seed)
    levels=sorted(set([3,4,k]))
    acc={}
    for t in range(trials):
        adj=[[False]*n for _ in range(n)]
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u][v]=adj[v][u]=True
        for s in levels:
            per={}; dist={}
            for V in itertools.combinations(range(n),s):
                M=0
                for i in range(s):
                    for j in range(i+1,s):
                        if not adj[V[i]][V[j]]: M|=(1<<V[i])|(1<<V[j])
                if M==0: continue
                a=bin(M).count('1')
                per[a]=per.get(a,0)+1
                dist.setdefault(a,set()).add(M)
            for a in per:
                key=(s,a); d=acc.setdefault(key,[0,0])
                d[0]+=per[a]; d[1]+=len(dist[a])
    rows=[]
    for (s,a),(P,D) in sorted(acc.items()):
        P/=trials; D/=trials
        w=falling(k,a)/falling(n,a)
        rows.append((s,a,P,D,P/D,P*w,D*w,D/comb(n,a)))
    return p,rows
if __name__=="__main__":
    for n,k,tr in [(16,5,10),(20,5,6),(24,5,3),(16,6,10),(20,6,4),(24,6,2)]:
        p,rows=run(n,k,tr)
        print(f"n={n} k={k} p={p:.3f}")
        print(" s a  per-gate#  distinct#  mult  sum-mass  distinct-mass  frac_a")
        for r in rows:
            if r[5]>1e-3 or r[1]<=4:
                print(f" {r[0]} {r[1]:2d} {r[2]:10.1f} {r[3]:9.1f} {r[4]:6.2f} {r[5]:9.3f} {r[6]:9.3f} {r[7]:.3f}")
        sys.stdout.flush()
