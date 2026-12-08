# Round 1478: (1) classify the exceptions (level drop, no surplus) by R519 at T: type B = a,b,a+b outside col(A_T) (T bad-like),
# type O = a,b inside col(A_T) with omega = 0, other; (2) in-degree of slots: number of bad S0 = T + w mapping validly to T, versus capacity.
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1472_canon import data, pivots
    from r1476_slot import solve, mat, col
def classify(a,T,u,v):
    S=sorted(T)
    if not S: return "empty T"
    B=mat(a,S); av=col(a,S,u); bv=col(a,S,v)
    xa=solve(B,av); xb=solve(B,bv); xab=solve(B,(av+bv)%2)
    if xa is None and xb is None and xab is None: return "B: span(a,b) outside col"
    if xa is not None and xb is not None: return "O: a,b inside, omega="+str(int(xa@bv)%2)
    return "other"
exc={}; ratio_hist={}; maxratio=0
def run(graphs):
    global maxratio
    for a in graphs:
        if sub_rank(a,list(range(len(a))))==0: continue
        for (u,v) in pivots(a):
            D=data(a,u,v); indeg={}
            for S0,(y,x0,c) in D.items():
                if x0!=y-1: continue
                for w in S0:
                    T=S0-{w}
                    if D[T][0]==y-1:
                        if D[T][2]==0:
                            k=classify(a,T,u,v); exc[k]=exc.get(k,0)+1
                        else: indeg[T]=indeg.get(T,0)+1
            for T,d in indeg.items():
                r=d/D[T][2]; ratio_hist[d]=ratio_hist.get(d,0)+1; maxratio=max(maxratio,r)
N=6; pairs=list(itertools.combinations(range(N),2))
run(adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]) for code in range(1,1<<len(pairs)))
random.seed(1477); p7=list(itertools.combinations(range(7),2))
run(adj_from(7,[e for e in p7 if random.random()<random.choice([0.3,0.5,0.7])]) for _ in range(800))
print("exceptions by type:",exc)
print("slot in-degree histogram (in-degree: count):",dict(sorted(ratio_hist.items())),"; max in-degree/capacity:",maxratio)
