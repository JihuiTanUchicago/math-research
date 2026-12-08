# Round 1479: exact Hall check (maximum b-matching) for the min-degree pivot on random 9-vertex graphs.
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1472_canon import pivots
    from r1473_hall import full_matching
random.seed(14799); N=9; P=list(itertools.combinations(range(N),2)); tot=0; fail=0
for g in range(200):
    a=adj_from(N,[e for e in P if random.random()<random.choice([0.25,0.4,0.55,0.7])])
    if sub_rank(a,list(range(N)))==0: continue
    tot+=1; fail+= not any(full_matching(a,u,v)[0] for (u,v) in pivots(a))
print(f"9 vertices: {tot} random graphs; graphs where no min-degree-rule pivot satisfies Hall: {fail}")
