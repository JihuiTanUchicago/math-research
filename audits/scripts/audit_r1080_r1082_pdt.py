"""Auditor (run 55): independent exact DT / PDT depth for the falsified-clause search problem (n <= 6),
for proofs/RES_PARITY_CLAUDE.md section 5, and a test of the XOR-lift lemma on random small CNFs.
A clause is (vars, forbidden assignment). States are affine subspaces as point bitmasks."""
import sys, itertools, random
sys.setrecursionlimit(10000)
def solver(n, clauses):
    pts=range(1<<n)
    F=[]
    for vs,al in clauses:
        F.append(sum(1<<p for p in pts if all((p>>v)&1==a for v,a in zip(vs,al))))
    full=(1<<(1<<n))-1
    assert not (full & ~_or(F)), "satisfiable"
    H=[sum(1<<p for p in pts if bin(p&f).count('1')%2==0) for f in range(1<<n)]
    def depth(forms):
        memo={}
        def rec(S):
            if S in memo: return memo[S]
            for Fc in F:
                if S & ~Fc == 0: memo[S]=0; return 0
            best=99
            for f in forms:
                A=S&H[f]; B=S&~H[f]
                if A==0 or B==0: continue
                a=rec(A)
                if a+1>=best: continue
                b=rec(B)
                best=min(best,1+max(a,b))
            memo[S]=best; return best
        return rec(full)
    return depth([1<<i for i in range(n)]), depth(list(range(1,1<<n)))
def _or(L):
    r=0
    for x in L: r|=x
    return r
def tseitin(edges, nv):
    cl=[]
    for v in range(nv):
        E=[i for i,e in enumerate(edges) if v in e]
        ch=1 if v==0 else 0
        for al in itertools.product((0,1),repeat=len(E)):
            if sum(al)%2!=ch: cl.append((tuple(E),al))
    return len(edges), cl
def xorlift(n, cl):
    out=[]
    for vs,al in cl:
        for ys in itertools.product((0,1),repeat=len(vs)):
            out.append((tuple(vs)+tuple(v+n for v in vs), tuple(ys)+tuple(y^a for y,a in zip(ys,al))))
    return 2*n, out
def main():
    G={"triangle":([(0,1),(1,2),(0,2)],3),"C4":([(0,1),(1,2),(2,3),(3,0)],4),
       "K4":([(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],4),"K23":([(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)],5)}
    for name,(E,nv) in G.items():
        n,cl=tseitin(E,nv); print("Tseitin",name,"n=%d"%n,"DT,PDT =",solver(n,cl))
    n,cl=tseitin(*G["triangle"]); n2,cl2=xorlift(n,cl); print("XOR-lifted triangle n=%d"%n2,"DT,PDT =",solver(n2,cl2))
    # lemma: PDT(F o XOR) <= PDT(F) + w on random unsatisfiable CNFs with 3 variables
    random.seed(55); worst=None; cnt=0
    while cnt<60:
        w=random.choice((2,3)); m=random.randint(4,8)
        cl=list({(vs,al) for vs,al in ((tuple(sorted(random.sample(range(3),w))),tuple(random.randint(0,1) for _ in range(w))) for _ in range(m))})
        try: d=solver(3,cl)
        except AssertionError: continue
        n2,cl2=xorlift(3,cl); d2=solver(n2,cl2); cnt+=1
        assert d2[1]<=d[1]+w, (cl,d,d2)
        if worst is None or d2[1]-d[1]>worst: worst=d2[1]-d[1]
    print("XOR-lift lemma on %d random unsatisfiable CNFs (3 variables, width 2 or 3): holds; largest PDT increase"%cnt,worst)
if len(sys.argv)<2: main()
def php():
    v=lambda i,h: 2*i+h
    cl=[((v(i,0),v(i,1)),(0,0)) for i in range(3)]+[((v(i,h),v(j,h)),(1,1)) for h in range(2) for i in range(3) for j in range(i)]
    print("PHP(3->2) n=6 DT,PDT =",solver(6,cl))
php()
