# Round 1483: (REC) adversarial search seeded with the F245/F246 graphs (9 vertices), q = 0.271, 200 steps each.
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1482_recadv import best_deficit
seeds=[[396,368,409,245,46,410,394,109,103],[108,196,499,385,100,213,183,366,140],[498,281,408,326,327,449,57,37,63],[498,337,464,448,455,385,159,381,191]]
random.seed(1483); P=list(itertools.combinations(range(9),2)); q=0.2707
for s in seeds:
    a=list(s); cur=best_deficit(a,q); start=cur
    for it in range(200):
        e=random.choice(P); b=list(a); b[e[0]]^=1<<e[1]; b[e[1]]^=1<<e[0]
        if not any(b): continue
        d=best_deficit(b,q)
        if d>=cur: a,cur=b,d
    print(f"seed {s[:3]}...: start deficit {start:+.2e}, after 200 steps {cur:+.2e}")
