"""Auditor (run 55): checks for proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md.
modes: lp (table of section 2, g_q of section 4, GV lengths), planes (section 8), union (section 7 counting)."""
import sys, math, itertools
def Hq(x,q):
    if x<=0: return 0.0
    if x>=1: return math.log(q-1,q)
    return x*math.log(q-1,q)-x*math.log(x,q)-(1-x)*math.log(1-x,q)
def bis(f,lo,hi):
    for _ in range(200):
        m=(lo+hi)/2
        if f(lo)*f(m)<=0: hi=m
        else: lo=m
    return (lo+hi)/2
def lp():
    for q in (2,3,4,7,8,16):
        th=1-1/q
        plot=bis(lambda d:(1-d/th)-d,1e-9,th-1e-9)
        J=lambda d: th*(1-math.sqrt(1-d/th))
        eb=bis(lambda d:(1-Hq(J(d),q))-d,1e-9,th-1e-9)
        mr=lambda d: Hq((q-1-(q-2)*d-2*math.sqrt((q-1)*d*(1-d)))/q,q)
        m1=bis(lambda d:mr(d)-d,1e-9,th-1e-9)
        gv=bis(lambda d:(1-Hq(d,q))-d,1e-9,th-1e-9)
        print("q=%d Plotkin %.4f EB %.4f MRRW1 %.4f  GV g_q %.4f"%(q,1/plot,1/eb,1/m1,1/gv))
    # exact Varshamov lengths for k=D: least N with sum_{i<=D-2} C(N-1,i) < 2^(N-k)
    for k in (20,40,60):
        N=k
        while sum(math.comb(N-1,i) for i in range(k-1))>=2**(N-k): N+=1
        print("GV length k=D=%d: %d ratio %.3f"%(k,N,N/k))
def planes():
    pts=range(8)
    P=frozenset(frozenset(s) for s in itertools.combinations(pts,4)
                if (s[0]^s[1]^s[2]^s[3])==0)
    assert len(P)==14
    fams=set(); cnt=0
    for pi in itertools.permutations(pts):
        Q=frozenset(frozenset(pi[i] for i in s) for s in P)
        if not (P&Q): cnt+=1; fams.add(Q)
    fams=list(fams)
    dis=sum(1 for i in range(len(fams)) for j in range(i) if not (fams[i]&fams[j]))
    print("permutations with P disjoint from pi(P):",cnt,"distinct families:",len(fams),"disjoint pairs among them:",dis)
    words={sum(1<<i for i in pts if bin(i&a).count('1')%2==c) for a in range(8) for c in (0,1)}
    assert len(words)==16
    for s in itertools.combinations(pts,4):
        m=sum(1<<i for i in s)
        info=len({wd&m for wd in words})==16
        assert info==(frozenset(s) not in P)
    print("4-set is an information set of RM(1,3) iff not a plane: checked on all 70")
def union():
    for n in (100,400,10000,10**6):
        t=math.ceil(2*math.sqrt(n)); R=(t*t-2*t)*n/(n+2*t)
        print("n=%d t=%d R_max=%.1f = %.3f n ; (1+eps)n+2t with eps=1: %d"%(n,t,R,R/n,2*n+2*t))
{"lp":lp,"planes":planes,"union":union}[sys.argv[1]]()
