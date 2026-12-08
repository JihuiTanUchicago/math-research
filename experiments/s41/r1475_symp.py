# Round 1475: (1) is "a, b, a+b outside col(A_S0)" also sufficient for badness? (2) degree-ratio test for Hall (C1387):
# d_out(S0) = number of valid deletions w of a bad S0; d_in(T) = number of bad S0 = T + w with valid deletion to T; capacity c(T).
# If min d_out >= max d_in/c (per pivot), Hall holds by double counting.
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1472_canon import data, pivots
def incol(a,S0,vec_vertex):
    # is column of vec_vertex restricted to S0 in col(A_S0)?  rank test
    S=list(S0); return sub_rank_aug(a,S,[vec_vertex])==sub_rank_rows(a,S)
def rows_of(a,S,extra_cols):
    rows=[]
    for x in S:
        m=0
        for t,y in enumerate(S):
            if a[x]>>y&1: m|=1<<t
        for t,z in enumerate(extra_cols):
            if a[x]>>z&1: m|=1<<(len(S)+t)
        rows.append(m)
    return rows
def rank_masks(rows):
    rows=list(rows); r=0; bits=max([x.bit_length() for x in rows]+[0])
    for bit in range(bits):
        piv=next((i for i in range(r,len(rows)) if rows[i]>>bit&1),None)
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>bit&1: rows[i]^=rows[r]
        r+=1
    return r
def outside(a,S,col_sets):
    base=rank_masks(rows_of(a,S,[])); res=[]
    for cs in col_sets:
        rows=rows_of(a,S,[])
        v=0
        for z in cs:
            for i,x in enumerate(S):
                if a[x]>>z&1: rows[i]^=0  # placeholder
        # column vector = xor of columns of the vertices in cs restricted to S
        col=[sum((a[x]>>z)&1 for z in cs)%2 for x in S]
        rows2=[rows[i]|(col[i]<<len(S)) for i in range(len(S))]
        res.append(rank_masks(rows2)>base)
    return res
stats={"bad":0,"crit_true_not_bad":0,"bad_not_crit":0}; ratio_fail=0; piv_tot=0
def survey(graphs,label):
    global ratio_fail,piv_tot
    for a in graphs:
        if sub_rank(a,list(range(len(a))))==0: continue
        for (u,v) in pivots(a):
            D=data(a,u,v); piv_tot+=1
            bad=[S for S,(y,x0,c) in D.items() if x0==y-1]
            for S,(y,x0,c) in D.items():
                crit=all(outside(a,sorted(S),[[u],[v],[u,v]])) if S else False
                isbad=(x0==y-1)
                stats["bad"]+=isbad; stats["crit_true_not_bad"]+=crit and not isbad; stats["bad_not_crit"]+=isbad and not crit
            if not bad: continue
            dout={S:[S-{w} for w in S if D[S-{w}][0]==D[S][0]-1 and D[S-{w}][2]>0] for S in bad}
            din={}
            for S,Ts in dout.items():
                for T in Ts: din[T]=din.get(T,0)+1
            if min(len(t) for t in dout.values()) < max(din[T]/D[T][2] for T in din)-1e-12: ratio_fail+=1
    print(f"{label}: badness counts {stats}; pivots {piv_tot}; degree-ratio condition fails in {ratio_fail}")
N=6; pairs=list(itertools.combinations(range(N),2))
survey((adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]) for code in range(1,1<<len(pairs))),"6 vertices (all)")
random.seed(1475); p7=list(itertools.combinations(range(7),2))
survey((adj_from(7,[e for e in p7 if random.random()<random.choice([0.3,0.5,0.7])]) for _ in range(800)),"+ 7 vertices (800 random, cumulative)")
