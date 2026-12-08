"""Round 1500: order-q^2 coefficient of the k-step pivot recursion at j = 1. After k successive pivots the recursion at j = 1
   reads P(X_A >= 1) >= P(Bin(k, q^2) >= 1) + (1 - q^2)^k P(X_C >= 1) with C the k-fold Schur complement, so its q^2
   coefficient is |E(A)| - k - |E(C)|. Reports the best value over all pivot sequences (k = 1, 2) for the two F259 graphs."""
import sys, io, contextlib
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import schur
graphs=[l for l in open('experiments/s41/r1499_girth5_big.txt').read().split('\n') if l.strip()]
def ne(a): return sum(bin(x).count('1') for x in a)//2
for line in (4,9):
    es=[tuple(map(int,x.split('-'))) for x in graphs[line-1].split()]; N=1+max(max(e) for e in es)
    a=[0]*N
    for u,v in es: a[u]|=1<<v; a[v]|=1<<u
    E=len(es); best1=-99; best2=-99
    for u,v in es:
        b,_=schur(a,u,v); best1=max(best1,E-1-ne(b))
        Eb=[(x,y) for x in range(len(b)) for y in range(x+1,len(b)) if b[x]>>y&1]
        for x,y in Eb:
            c,_=schur(b,x,y); best2=max(best2,E-2-ne(c))
    print("graph line %d: best one-step q^2 coefficient %d; best two-step q^2 coefficient %d"%(line,best1,best2))
