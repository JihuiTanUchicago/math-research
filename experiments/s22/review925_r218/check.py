# Independent referee check of R218: all valid colourings (exhaustive per instance), acyclicity, tightness, nu_ind vs SAT.
import sys, random, itertools
from collections import defaultdict
sys.path.insert(0,'/home/claude/math-research/experiments/s22/review866')
from pat import tight
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); NUIND=int(sys.argv[3])
def formula(nv,nc):
    return [[(v,rng.random()<0.5) for v in rng.sample(range(nv),3)] for _ in range(nc)]
def cycles(cl):
    occ=defaultdict(list)
    for ci,c in enumerate(cl):
        for li,(v,pos) in enumerate(c): occ[v].append((ci,li+1,pos))
    return occ
def all_cycle_colourings(oc, need1):
    k=len(oc); n=4*k; att={}
    for j,(ci,li,pos) in enumerate(oc): att[4*j+1 if pos else 4*j]=li
    ps=sorted(att); out=[]
    for col in itertools.product((1,2,3),repeat=n):
        if any(col[i]==col[(i+1)%n] for i in range(n)): continue
        if any(att[p] in (col[(p-1)%n],col[p]) for p in ps): continue
        if need1:
            ok=True
            for idx,p in enumerate(ps):
                q=ps[(idx+1)%len(ps)]; L=(q-p)%n or n
                if 1 not in [col[(p+t)%n] for t in range(L)]: ok=False;break
            if not ok: continue
        out.append(col)
    return att,out
def build(cl,occ,choice):
    ve=defaultdict(dict); E=[]
    def add(u,w,c):
        assert c not in ve[u] and c not in ve[w]; e=len(E); E.append((u,w)); ve[u][c]=e; ve[w][c]=e
    for v,oc in occ.items():
        att,col=choice[v]; n=len(col)
        for i in range(n): add(('x',v,i),('x',v,(i+1)%n),col[i])
        for p,li in att.items():
            ci=[o[0] for o in oc if o[1]==li and (4*oc.index(o)+(1 if o[2] else 0))==p][0]
            add(('c',ci),('x',v,p),li)
    cells=[];pv=0
    for u in ve:
        r=[]
        for f in (1,2,3):
            if f in ve[u]: r.append(('e',ve[u][f]))
            else: pv+=1; r.append(('p',pv))
        cells.append(tuple(r))
    return cells
def acyc(cells):
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: x=par[x]
        return x
    for c in cells:
        a,b=f(('b',c[1])),f(('c',c[2]))
        if a==b: return False
        par[a]=b
    return True
def nuind(cells):
    n=len(cells); s=lambda i:i+1; byv=defaultdict(list)
    for i,c in enumerate(cells):
        for f in range(3): byv[(f,c[f])].append(i)
    cls=[]; top=n; uv={}
    for key,L in byv.items():
        if len(L)==2: cls.append([-s(L[0]),-s(L[1])])
        top+=1; uv[key]=top
        cls.append([-top]+[s(i) for i in L])
        for i in L: cls.append([top,-s(i)])
    for i,c in enumerate(cells): cls.append([s(i)]+[-uv[(f,c[f])] for f in range(3)])
    best=0
    for k in range(1,n+1):
        card=CardEnc.atleast([s(i) for i in range(n)],bound=k,top_id=top,encoding=EncType.seqcounter)
        with Glucose4(bootstrap_with=cls+card.clauses) as S:
            if S.solve(): best=k
            else: break
    return best
def sat(cl,nv):
    for a in itertools.product((0,1),repeat=nv):
        if all(any(a[v]==pos for v,pos in c) for c in cl): return True
    return False
stats=defaultdict(int)
for it in range(N):
    nv=rng.randint(3,5); nc=rng.randint(1,3); cl=formula(nv,nc); occ=cycles(cl)
    allc={v:all_cycle_colourings(oc,False) for v,oc in occ.items()}
    mod={v:all_cycle_colourings(oc,True) for v,oc in occ.items()}
    for v in occ:
        stats['cycles']+=1
        if not mod[v][1]: stats['NO modified colouring']+=1
        if len(occ[v])==1: stats['k=1 cycles']+=1; stats[('k=1 r',occ[v][0][1])]+=1
    # exhaustive over modified colourings: every cycle's colouring set independently; acyclicity is per-cycle-local,
    # but test full products when small, else random samples
    prods=1
    for v in occ: prods*=len(mod[v][1])
    combos=itertools.product(*[[(mod[v][0],c) for c in mod[v][1]] for v in occ]) if prods<=200 else \
        (tuple((mod[v][0],rng.choice(mod[v][1])) for v in occ) for _ in range(200))
    vs=list(occ)
    for combo in combos:
        cells=build(cl,occ,dict(zip(vs,combo))); stats['modified instances']+=1
        if not acyc(cells): stats['MODIFIED CYCLIC']+=1
    # unrestricted colourings: count cyclic, test tightness and nu_ind independence
    t=sum(2*len(oc) for oc in occ.values()); s=sat(cl,nv)
    for r in range(3):
        ch={v:(allc[v][0],rng.choice(allc[v][1])) for v in occ}; cells=build(cl,occ,ch)
        stats['unrestricted samples']+=1; stats['unrestricted cyclic']+= (not acyc(cells))
        if it<NUIND:
            stats['tight checked']+=1; stats['NOT TIGHT']+= (not tight(cells))
            nu=nuind(cells); stats['nu checked']+=1
            if nu!=(t if s else None) and not (not s and nu<=t-1): stats['NU MISMATCH']+=1
            if not s: stats['unsat nu checked']+=1
            stats[('nu const over colourings key',it)]=0
print({k:v for k,v in stats.items() if not (isinstance(k,tuple) and k[0].startswith('nu const'))})
