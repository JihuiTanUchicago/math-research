import random
exec(open('/tmp/rev/appA.py').read().split('random.seed(1)')[0])
random.seed(7); cnt=0; res=[]
while cnt<12:
    nv=4; m=random.randint(14,22)
    phi=[]
    for _ in range(m):
        vs=random.sample(range(1,nv+1),3); phi.append([v*random.choice((1,-1)) for v in vs])
    if satisfiable(phi): continue
    cnt+=1
    verts,E,adj,cells,cyc,att,occ=build(phi)
    t=sum(2*len(l) for l in occ.values())
    a=nu_ind_atleast(cells,t); b=nu_ind_atleast(cells,t-1)
    print(m,len(cells),'tight',is_tight(cells),'nu>=t',a,'nu>=t-1',b)
