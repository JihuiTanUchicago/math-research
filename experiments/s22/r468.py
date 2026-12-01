# r468.py (round 468): forward direction of the commutative relative construction (R081), over Q.
# Blocks: per clause (alpha v beta v gamma false-indicators) two matrices [[1,al],[be,w]], [[1,w],[ga,0]];
# per SAT variable x one Boolean block [[1,x],[x,x]] (rank<=1 iff x^2=x). Entry (r,c) <-> output monomial
# row var (a_i or b_i) times column var (c_i or d_i). U' = D + <p_i a_i, p_i b_i, r_i c_i, r_i d_i, y r'_i, z p'_i>
# + yZ + zZ + <x^2 : x local, including y, z>. Check: for every satisfying assignment, Q_* - sum F_i G_i lies in I_4(U')
# (monomial generators removed first; the rest must be y z * (element of D)).
import sympy as sp, itertools, sys
def run(clauses, nv, ell=1):
    lits_false=lambda lit,X: (1-X[abs(lit)-1]) if lit>0 else X[abs(lit)-1]   # indicator that literal is false
    xs=sp.symbols('X1:%d'%(nv+1)); ws=sp.symbols('W1:%d'%(len(clauses)+1))
    mats=[]
    for j,cl in enumerate(clauses):
        al,be,ga=[lits_false(l,xs) for l in cl]
        mats.append([[1,al],[be,ws[j]]]); mats.append([[1,ws[j]],[ga,0]])
    for x in xs: mats.append([[1,x],[x,x]])
    s=len(mats)
    V=lambda name: sp.symbols(name+'0:%d'%s)
    a,b,c,d,p,q,pp,qq,r,ss,rr,sss=[V(nm) for nm in ['a','b','c','d','p','q','pp','qq','r','s','rr','sq']]
    y,z=sp.symbols('y z')
    anc=[[sp.symbols('u%d_%d_%d'%(i,h,j)) for j in range(2*ell)] for i in range(s) for h in range(2)]
    P=[sum(anc[2*i][2*j]*anc[2*i][2*j+1] for j in range(ell)) for i in range(s)]
    R=[sum(anc[2*i+1][2*j]*anc[2*i+1][2*j+1] for j in range(ell)) for i in range(s)]
    A=[p[i]*q[i]+pp[i]*qq[i] for i in range(s)]; B=[r[i]*ss[i]+rr[i]*sss[i] for i in range(s)]
    mono=lambda i,rw,cl: [a[i],b[i]][rw]*[c[i],d[i]][cl]
    params=list(xs)+list(ws)
    Cfull=sum(sp.expand(mats[i][rw][cl])*mono(i,rw,cl) for i in range(s) for rw in range(2) for cl in range(2))
    C0=Cfull.subs({v:0 for v in params}); Dgens=[sp.expand(sp.diff(Cfull,v)) for v in params]
    Qs=sp.expand(sum((P[i]+A[i])*(R[i]+B[i]) for i in range(s))+y*z*C0)
    ancvars=set(v for blk in anc for v in blk)
    local=set(a+b+c+d+p+q+pp+qq+r+ss+rr+sss)|{y,z}
    monogens=[]
    for i in range(s): monogens+= [p[i]*a[i],p[i]*b[i],r[i]*c[i],r[i]*d[i],y*rr[i],z*pp[i]]
    def killed(m):  # monomial m (dict var->exp) divisible by a monomial generator / square / y- or z-anchor
        if any(e>=2 and v in local for v,e in m.items()): return True
        if (y in m or z in m) and any(v in ancvars for v in m): return True
        for g in monogens:
            gd=g.as_powers_dict()
            if all(m.get(v,0)>=e for v,e in gd.items()): return True
        return False
    ok=0; tot=0
    for assign in itertools.product([0,1],repeat=nv):
        X={xs[k]:assign[k] for k in range(nv)}
        if not all(any((assign[abs(l)-1]==1)==(l>0) for l in cl) for cl in clauses): continue
        Wv={ws[j]:1 for j in range(len(clauses))}
        for j,cl in enumerate(clauses):
            al,be,ga=[sp.sympify(lits_false(l,xs)).subs(X) for l in cl]; Wv[ws[j]]=al*be
        val={**X,**Wv}
        F=[];G=[]
        for i in range(s):
            M=[[sp.sympify(e).subs(val) for e in row] for row in mats[i]]
            assert sp.simplify(M[0][0]*M[1][1]-M[0][1]*M[1][0])==0
            vv=(1,M[1][0]); uu=(1,M[0][1])     # M = v u^T
            ui=uu[0]*c[i]+uu[1]*d[i]; vi=vv[0]*a[i]+vv[1]*b[i]
            F.append(P[i]+A[i]+y*ui); G.append(R[i]+B[i]+z*vi)
        Dexpr=sp.expand(Qs-sum(F[i]*G[i] for i in range(s))); Delta=sp.Poly(Dexpr,*sorted(Dexpr.free_symbols|{y,z},key=str))
        gens=Delta.gens; rest=0
        for mon,co in Delta.terms():
            m={gens[k]:e for k,e in enumerate(mon) if e}
            if not killed(m): rest+=co*sp.Mul(*[v**e for v,e in m.items()])
        rest=sp.expand(rest)
        # rest must be y*z*delta with delta in span(Dgens)
        delta=sp.expand(sp.cancel(rest/(y*z))) if rest!=0 else 0
        good=True
        if rest!=0:
            if sp.expand(delta*y*z-rest)!=0 or any(v in (delta.free_symbols if delta!=0 else set()) for v in (y,z)): good=False
            else:
                cs=sp.symbols('k0:%d'%len(Dgens))
                eqs=sp.Poly(sp.expand(delta-sum(cs[t]*Dgens[t] for t in range(len(Dgens)))),*sorted(delta.free_symbols|set().union(*[g.free_symbols for g in Dgens]),key=str)).coeffs()
                good=bool(sp.solve(eqs,cs,dict=True)) or all(e==0 for e in eqs)
        tot+=1; ok+=good
    return ok,tot,s
for clauses,nv in [([(1,2,3)],3),([(1,-2,3),(-1,2,-3)],3),([(1,2,-3),(-1,-2,3),(2,3,1)],3)]:
    ok,tot,sb=run(clauses,nv)
    print('clauses',clauses,'blocks s =',sb,': forward difference in I_4(U\') for',ok,'of',tot,'satisfying assignments')
