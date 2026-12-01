# r481.py (round 481): YES direction of R086 in the commutative ring F_2[x]: the R007 relative gadget (clause blocks only,
# disjoint-block anchor, ell=1) with F_i=P_i+A_i+y u_i, G_i=R_i+B_i+z v_i. Check over GF(2) (polynomials, NOT exterior):
# (a) every F_i, G_i pair has disjoint variable sets; (b) Delta = Q_* - sum F_i G_i is multilinear; (c) every monomial of Delta is
# assigned to a generator H (monomial generator or y*anchor / z*anchor) with a cofactor monomial disjoint from H, except the
# yz*(outputs) part, which must equal yz*d with d in span(D) over GF(2).
import sympy as sp, itertools
def run(clauses,nv):
    lf=lambda l,X: (1+X[abs(l)-1]) if l>0 else X[abs(l)-1]     # false indicator over F_2
    xs=sp.symbols('X1:%d'%(nv+1)); ws=sp.symbols('W1:%d'%(len(clauses)+1))
    mats=[]
    for j,cl in enumerate(clauses):
        al,be,ga=[lf(l,xs) for l in cl]
        mats.append([[1,al],[be,ws[j]]]); mats.append([[1,ws[j]],[ga,0]])
    s=len(mats)
    V=lambda nm: sp.symbols(nm+'0:%d'%s)
    a,b,c,d,p,q,pp,qq,r,ss,rr,sq=[V(nm) for nm in ['a','b','c','d','p','q','pp','qq','r','s','rr','sq']]
    y,z=sp.symbols('y z')
    U1=V('U'); U2=V('Uu'); W1=V('Vv'); W2=V('Vw')       # anchor blocks: P_i=U1*U2, R_i=W1*W2
    P=[U1[i]*U2[i] for i in range(s)]; R=[W1[i]*W2[i] for i in range(s)]
    A=[p[i]*q[i]+pp[i]*qq[i] for i in range(s)]; B=[r[i]*ss[i]+rr[i]*sq[i] for i in range(s)]
    mono=lambda i,rw,cl: [a[i],b[i]][rw]*[c[i],d[i]][cl]
    params=list(xs)+list(ws)
    Cfull=sp.expand(sum(sp.expand(mats[i][rw][cl])*mono(i,rw,cl) for i in range(s) for rw in range(2) for cl in range(2)))
    C0=Cfull.subs({v:0 for v in params}); Dg=[sp.expand(sp.diff(Cfull,v)) for v in params]
    Qs=sp.expand(sum((P[i]+A[i])*(R[i]+B[i]) for i in range(s))+y*z*C0)
    anchor=set(U1+U2+W1+W2)
    gens=[]
    for i in range(s): gens+= [p[i]*a[i],p[i]*b[i],r[i]*c[i],r[i]*d[i],y*rr[i],z*pp[i]]
    gens+= [y*v for v in anchor]+[z*v for v in anchor]
    res=[]
    for assign in itertools.product([0,1],repeat=nv):
        X={xs[k]:assign[k] for k in range(nv)}
        if not all(any((assign[abs(l)-1]==1)==(l>0) for l in cl) for cl in clauses): continue
        val=dict(X)
        for j,cl in enumerate(clauses):
            al,be,ga=[sp.sympify(lf(l,xs)).subs(X)%2 for l in cl]; val[ws[j]]=(al*be)%2
        F=[];G=[]; disjoint=True
        for i in range(s):
            M=[[sp.sympify(e).subs(val)%2 for e in row] for row in mats[i]]
            assert (M[0][0]*M[1][1]-M[0][1]*M[1][0])%2==0
            ui=c[i]+M[0][1]*d[i]; vi=a[i]+M[1][0]*b[i]
            Fi=P[i]+A[i]+y*ui; Gi=R[i]+B[i]+z*vi
            disjoint&= not (Fi.free_symbols & Gi.free_symbols)
            F.append(Fi); G.append(Gi)
        Dlt=sp.Poly(Qs-sum(F[i]*G[i] for i in range(s)),*sorted((Qs.free_symbols|{y,z}|set().union(*[f.free_symbols for f in F+G])),key=str),modulus=2)
        gl=Dlt.gens; multilinear=True; leftover=0; okassign=True
        for mon,co in Dlt.terms():
            if co%2==0: continue
            m={gl[k]:e for k,e in enumerate(mon) if e}
            if any(e>1 for e in m.values()): multilinear=False
            term=sp.Mul(*[v**e for v,e in m.items()])
            hit=None
            for g in gens:
                gv=g.free_symbols
                if all(v in m for v in gv): hit=g; break
            if hit is None: leftover+=term
            else:
                cof=sp.cancel(term/hit)
                if cof.free_symbols & hit.free_symbols: okassign=False
        leftover=sp.expand(leftover)
        # leftover must be y*z*d with d in span_GF2(Dg)
        good_left=True
        if leftover!=0:
            dpart=sp.expand(sp.cancel(leftover/(y*z)))
            if sp.expand(dpart*y*z-leftover)!=0: good_left=False
            else:
                # solve over GF(2): dpart = sum k_t Dg_t
                monos=sorted({mm for g in Dg+[dpart] for mm in sp.Poly(g,*sorted(set().union(*[gg.free_symbols for gg in Dg])|dpart.free_symbols,key=str)).monoms()})
                gensD=sorted(set().union(*[gg.free_symbols for gg in Dg])|dpart.free_symbols,key=str)
                def vec(e): 
                    pl=sp.Poly(e,*gensD); return [int(pl.coeff_monomial(mm))%2 for mm in monos]
                Mx=sp.Matrix([vec(g) for g in Dg]).T; bv=sp.Matrix(vec(dpart))
                r1=Mx.rank(iszerofunc=lambda x: x%2==0); 
                # GF(2) rank via sympy's GF
                from sympy.polys.matrices import DomainMatrix
                from sympy import GF
                Md=DomainMatrix.from_Matrix(Mx).convert_to(GF(2)); Mb=DomainMatrix.from_Matrix(Mx.row_join(bv)).convert_to(GF(2))
                good_left= Md.rank()==Mb.rank()
        res.append((disjoint,multilinear,okassign,good_left))
    return res
for clauses,nv in [([(1,2,3)],3),([(1,-2,3),(-1,2,-3)],3)]:
    rs=run(clauses,nv)
    print('clauses',clauses,'assignments',len(rs),'all disjoint/multilinear/assignable/D-part ok:',[all(x[k] for x in rs) for k in range(4)])
