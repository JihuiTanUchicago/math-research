# (1) The R097 projection gap: in a 3-partite H with two edges sharing parts 1,2, the projections to {1,2,D}
#     are comparable under every choice of orders (same first two coordinates).
# (2) GR_D of padded R114 tensors = VC + m: the zero set of the monomials prod_{v in e} x_v is the union of
#     coordinate subspaces of covers; check min cover by ILP equals VC(H) + m on random instances.
import random, sys
sys.path.insert(0,'.')
from r625_srasym import tau
H=[(0,0,0),(0,0,1)]
proj=[(e[0],e[1],('p',i)) for i,e in enumerate(H)]
print("projections",proj,"-> share coordinates 1,2, so comparable under any orders: antichain fails")
random.seed(634); ok=tot=0
for trial in range(40):
    n=random.randint(3,5); E=sorted({tuple(random.randrange(n) for _ in range(3)) for _ in range(random.randint(n,3*n))})
    m=random.randint(1,4)
    ids={}; Ei=[tuple(ids.setdefault((f,x),len(ids)) for f,x in enumerate(e)) for e in E]
    vc=tau(Ei,len(ids))
    E2=E+[(('d',j),)*3 for j in range(m)]
    ids={}; E2i=[tuple(ids.setdefault((f,x),len(ids)) for f,x in enumerate(e)) for e in E2]
    tot+=1; ok+= tau(E2i,len(ids))==vc+m
print(f"cover number of padded hypergraph = VC + m: {ok}/{tot}")
