# Controls for r60.py and the star + triangle-like sub-case.
import itertools, sys
src=open('r60.py').read()
head=src.split("rowsof=")[0]
def run(Tlist,label):
    g={}
    code=head.replace("T=[(i,j,5+k) for k,(i,j) in enumerate(edges)]","T=TT")
    g['TT']=Tlist
    exec(code,g)
    body="rowsof="+src.split("rowsof=")[1].split("res=dfs(())")[0]
    exec(body,g)
    r=g['dfs'](())
    print(label,': Xi_1 found' if g['found'] else ': no Xi_1',' nodes',g['nodes'],flush=True)
# positive control: triangle tensor on (0,1,2 ; 5,6,7) plus one monomial (3,4,8); variable 9 unused
run([(0,1,5),(1,2,6),(0,2,7),(3,4,8)],'control (triangle piece + star, must be found)')
run([(i,j,5+k) for k,(i,j) in enumerate([(0,1),(1,2),(2,3),(3,4),(4,0)])],'C5')
# star + triangle-like: support dimension of T mod l for every linear form l
N=10
T=[(i,j,5+k) for k,(i,j) in enumerate([(0,1),(1,2),(2,3),(3,4),(4,0)])]
def supp_mod(l):
    p=l.bit_length()-1; rest=[i for i in range(N) if (l>>i)&1 and i!=p]
    cub={}
    for t in T:
        terms=[frozenset(t)]
        if p in t:
            others=[v for v in t if v!=p]
            terms=[frozenset(others+[r]) for r in rest if r not in others]
        for m in terms:
            if len(m)==3: cub[m]=cub.get(m,0)^1
    mons=[m for m,c in cub.items() if c]
    # support = rank of the contraction map: for each variable v, the quadric dT/dv
    vecs=[]
    quad={}
    for v in range(N):
        if v==p: continue
        w=0
        for m in mons:
            if v in m:
                q=m-{v}
                if q not in quad: quad[q]=len(quad)
                w^=1<<quad[q]
        vecs.append(w)
    piv={}; r=0
    for w in vecs:
        while w:
            h=w.bit_length()-1
            if h in piv: w^=piv[h]
            else: piv[h]=w; r+=1; break
    return r
m=min(supp_mod(l) for l in range(1,1<<N))
print('min over all 1023 linear forms l of support dim of T_C5 mod l:',m,'(a triangle-like piece needs <= 6)')
