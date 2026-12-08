# Round 1462: (i) monotonicity f(A) <= f(A_W) for every principal submatrix; (ii) certificate: a nonsingular principal submatrix A_W
# with |W| = rank(A) whose graph is NF (complete no-fill pivot sequence) proves C1377 for A. Test coverage and exact f on non-NF families.
import itertools, math, sys, random
sys.path.insert(0,'experiments/s41')
from r1461_pivot import adj_from, sub_rank, f
from r1461_nf import nf
def induced(a,W):
    idx={v:t for t,v in enumerate(W)}; b=[0]*len(W)
    for v in W:
        for w in W:
            if a[v]>>w&1: b[idx[v]]|=1<<idx[w]
    return tuple(b)
def certified(a):
    N=len(a); r=sub_rank(a,list(range(N)))
    if r==0: return True
    for W in itertools.combinations(range(N),r):
        if sub_rank(a,list(W))==r and nf(induced(a,list(W))): return True
    return False
q=2*math.exp(-2)
for N in range(2,7):
    pairs=list(itertools.combinations(range(N),2)); tot=0; cert=0; nfc=0
    for code in range(1,1<<len(pairs)):
        a=adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]); tot+=1
        nfc+=nf(tuple(a)); cert+=certified(a)
    print(f"N={N}: NF {nfc}/{tot}, certified (NF nonsingular principal W of size rank) {cert}/{tot}")
def fam(name,N,E):
    a=adj_from(N,E); r=sub_rank(a,list(range(N))); fa=f(a,q); tg=(1-q*q/2)**(r/2)
    print(f"{name:22s} N={N:2d} rank={r:2d}: f={fa:.5f} target={tg:.5f} ratio={fa/tg:.4f} NF={nf(tuple(a))} certified={certified(a)}")
for n in range(4,13): fam(f"cycle C{n}",n,[(i,(i+1)%n) for i in range(n)])
fam("grid 3x3",9,[(3*i+j,3*i+j+1) for i in range(3) for j in range(2)]+[(3*i+j,3*(i+1)+j) for i in range(2) for j in range(3)])
fam("grid 3x4",12,[(4*i+j,4*i+j+1) for i in range(3) for j in range(3)]+[(4*i+j,4*(i+1)+j) for i in range(2) for j in range(4)])
fam("Petersen",10,[(i,(i+1)%5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]+[(i,i+5) for i in range(5)])
random.seed(1462)
for t in range(4):
    while True:
        pts=list(range(12))*3; random.shuffle(pts); E=set(); ok=True
        for i in range(0,36,2):
            u,v=sorted((pts[i],pts[i+1]))
            if u==v or (u,v) in E: ok=False; break
            E.add((u,v))
        if ok: break
    fam(f"random 3-regular #{t}",12,sorted(E))
