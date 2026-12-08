# Round 1479: search for counterexamples to C1388 (a) in-degree <= 2 and (b) no omega = 0 non-surplus slots, on 8- and 9-vertex graphs.
import itertools, sys, io, contextlib, random, time
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1472_canon import data, pivots
    from r1478_indeg import classify
random.seed(1479); t0=time.time()
res={}
for N,count in [(8,400),(9,120)]:
    P=list(itertools.combinations(range(N),2)); maxin=0; hist={}; omega0=0; ex=0; ce=None
    for g in range(count):
        a=adj_from(N,[e for e in P if random.random()<random.choice([0.25,0.4,0.55,0.7])])
        if sub_rank(a,list(range(N)))==0: continue
        for (u,v) in pivots(a):
            D=data(a,u,v); indeg={}
            for S0,(y,x0,c) in D.items():
                if x0!=y-1: continue
                for w in S0:
                    T=S0-{w}
                    if D[T][0]!=y-1: continue
                    if D[T][2]==0:
                        ex+=1
                        if classify(a,T,u,v).startswith("O"): omega0+=1
                    else: indeg[T]=indeg.get(T,0)+1
            for T,d in indeg.items():
                hist[d]=hist.get(d,0)+1
                if d>maxin: maxin=d; ce=(a,(u,v),sorted(T))
    print(f"N={N}: {count} random graphs; slot in-degree histogram {dict(sorted(hist.items()))}; max {maxin}; exceptions {ex}, of omega=0 type {omega0}; time {time.time()-t0:.0f}s")
    if maxin>2: print("   counterexample to (a): adjacency masks",ce[0],"pivot",ce[1],"slot",ce[2])
