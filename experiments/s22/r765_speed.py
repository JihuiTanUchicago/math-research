import sympy as sp, time, itertools, functools, operator
cells=[(2,0,1),(2,3,2),(0,1,3),(0,2,0)]; gp=2; k=1; r=3
pat={(2,0,1):([0,1],[1,2]),(2,3,2):([2],[0]),(0,1,3):([0,1],[1,2]),(0,2,0):([2],[0])}
def build(mode):
    syms={}; nz=[]
    def v(name):
        if name not in syms: syms[name]=sp.Symbol(name); nz.append(syms[name])
        return syms[name]
    B={x[1]:[v('b%d_%d'%(x[1],i)) if i in pat[x][0] else 0 for i in range(r)] for x in cells}
    C={x[2]:[v('c%d_%d'%(x[2],i)) if i in pat[x][1] else 0 for i in range(r)] for x in cells}
    N=v('N'); s=v('s'); eqs=[]
    for i in range(r):
        for j in range(r):
            eqs.append(sp.expand(sum((1 if x[0]==gp else N)*B[x[1]][i]*C[x[2]][j] for x in cells)-(s if (i,j)==(k,k) else 0)))
    gens=list(nz)
    if mode=='inv':
        for z in nz: t=sp.Symbol('t_'+z.name); eqs.append(z*t-1); gens.append(t)
    else:
        t=sp.Symbol('T'); eqs.append(functools.reduce(operator.mul, nz)*t-1); gens.append(t)
    return eqs,gens
for mode in ('inv','single'):
    eqs,gens=build(mode); t0=time.time()
    G=sp.groebner(eqs,*gens,order='grevlex'); print(mode, G.exprs==[1], round(time.time()-t0,2), flush=True)
