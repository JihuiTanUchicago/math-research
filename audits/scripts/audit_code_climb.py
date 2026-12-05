"""Auditor (run 55): hill climbing for a binary [N,k,>=d] code (existence witness). Usage: N k d"""
import sys, random
N,k,d=map(int,sys.argv[1:4]); random.seed(1)
def minw(cols): return min(sum(bin(f&c).count('1')&1 for c in cols) for f in range(1,1<<k))
def low(cols): return sum(max(0,d-sum(bin(f&c).count('1')&1 for c in cols)) for f in range(1,1<<k))
for trial in range(200):
    cols=[random.randrange(1,1<<k) for _ in range(N)]; s=low(cols)
    for it in range(3000):
        if s==0: break
        i=random.randrange(N); old=cols[i]; cols[i]=random.randrange(1,1<<k); t=low(cols)
        if t<=s: s=t
        else: cols[i]=old
    if s==0:
        rk=len({sum(((c>>b)&1)<<j for j,c in enumerate(cols)) for b in range(k)})
        print("[%d,%d,>=%d] found, min weight %d, columns %s"%(N,k,d,minw(cols),sorted(cols))); break
else: print("not found")
