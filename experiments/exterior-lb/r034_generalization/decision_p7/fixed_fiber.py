"""Exact two-row completion for a fixed list of pure quadratic factors, over F2."""
from itertools import combinations
import ctypes as C
from ctypes.util import find_library
import re
import sys


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def pure_list(lam):
    h = pow(lam, -1, 7)
    forms = []
    for i in range(7):
        y, w, z = i, 14+(lam*i)%7, 7+(i+1-h)%7
        forms.extend([{(1<<y)|(1<<w)}, {(1<<w)|(1<<z)}])
    return forms


def build_rows(forms, lam):
    equations = {}
    for j in range(14):
        for v in range(21):
            for m in forms[j^1]:
                if not (1<<v)&m:
                    key = m | (1<<v)
                    equations[key] = equations.get(key,0) ^ (1<<(21*j+v))
    targets = [{(1<<i)|(1<<(7+(r+i)%7))|(1<<(14+(r+lam*i)%7)) for i in range(7)} for r in range(2)]
    pivots = {}
    for key in sorted(set(equations).union(*targets)):
        row = equations.get(key,0)
        rhs = int(key in targets[0]) + 2*int(key in targets[1])
        while row:
            pivot = row.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = row, rhs
                break
            prior, val = pivots[pivot]
            row ^= prior
            rhs ^= val
        if not row and rhs:
            raise ValueError("inconsistent cubic equations",key,rhs)
    free = 0
    expr = []
    for j in range(294):
        if j not in pivots:
            expr.append((1<<free,0))
            free += 1
        else:
            row, rhs = pivots[j]
            coeff = 0
            for i in bits(row ^ (1<<j)):
                coeff ^= expr[i][0]
                rhs ^= expr[i][1]
            expr.append((coeff,rhs))
    return expr, free


def complete(lam):
    forms=pure_list(lam)
    # The supplied pure factors share w in each pair, hence the pure sum vanishes.
    assert all(a & b for j in range(0,14,2) for a in forms[j] for b in forms[j+1])
    expr, k=build_rows(forms,lam)
    print("lambda",lam,"cubic matrix rank",294-k,"free coefficients per row",k,flush=True)
    # Pack row-r affine forms as masks over k free coordinates plus the constant.
    row=[[a | (((b>>r)&1)<<k) for a,b in expr] for r in range(2)]
    # Bilinear monomial (s,t) uses index (k+1)*s+t, with k denoting 1.
    def outer(a,b):
        out=0
        for i in bits(a):
            out ^= b<<((k+1)*i)
        return out
    equations=[]
    for u,v in combinations(range(21),2):
        poly=0
        for f in range(14):
            poly ^= outer(row[0][21*f+u],row[1][21*(f^1)+v])
            poly ^= outer(row[0][21*f+v],row[1][21*(f^1)+u])
        m=(1<<u)|(1<<v)
        slack=sum(1<<j for j in range(14) if m in forms[j^1])
        equations.append((u,v,poly,slack))
    const=(k+1)**2-1
    forced=[(u,v) for u,v,poly,s in equations if poly==1<<const and not s]
    if forced:
        print("UNSAT fixed pure list; constant-one residual coordinates",forced)
        return
    # Declare only free row coordinates and the x0*x1 factor coefficients.
    def name(side,i):
        return f"v{side}_{i}"
    names=[name(r,i) for r in range(2) for i in range(k)]+[f"d{i}" for i in range(14)]
    lines=["(set-option :timeout 15000)"]+[f"(declare-const {n} Bool)" for n in names]
    for u,v,poly,slack in equations:
        terms=[f"d{i}" for i in bits(slack)]
        for idx in bits(poly):
            a,b=divmod(idx,k+1)
            if a==k and b==k: terms.append("true")
            elif a==k: terms.append(name(1,b))
            elif b==k: terms.append(name(0,a))
            else: terms.append(f"(and {name(0,a)} {name(1,b)})")
        if terms:
            parity=terms[0] if len(terms)==1 else "(xor "+" ".join(terms)+")"
            lines.append("(assert (not "+parity+"))")
    z=C.CDLL(find_library("z3"))
    for fn,args,result in [("Z3_mk_config",[],C.c_void_p),("Z3_mk_context",[C.c_void_p],C.c_void_p),("Z3_eval_smtlib2_string",[C.c_void_p,C.c_char_p],C.c_char_p),("Z3_del_context",[C.c_void_p],None),("Z3_del_config",[C.c_void_p],None)]:
        f=getattr(z,fn); f.argtypes=args; f.restype=result
    cfg=z.Z3_mk_config(); ctx=z.Z3_mk_context(cfg)
    try:
        def run(cmd):
            return z.Z3_eval_smtlib2_string(ctx,cmd.encode()).decode().strip()
        status=run("\n".join(lines+["(check-sat)"]))
        print(status)
        if status!="sat": return
        assignment=dict(re.findall(r"\((\w+) (true|false)\)",run("(get-value ("+" ".join(names)+"))")))
        assert set(assignment)==set(names)
        choices=[(1<<k)|sum(1<<i for i in range(k) if assignment[name(r,i)]=="true") for r in range(2)]
        factors=[]
        for j,F in enumerate(forms):
            factor={m<<2 for m in F}
            for r in range(2):
                for v in range(21):
                    if (row[r][21*j+v]&choices[r]).bit_count()%2:
                        factor.add((1<<r)|(1<<(2+v)))
            if assignment[f"d{j}"]=="true": factor.add(3)
            factors.append(sorted(factor))
        print("Verified SAT witness:",list(zip(factors[::2],factors[1::2])))
    finally:
        z.Z3_del_context(ctx); z.Z3_del_config(cfg)


if __name__=="__main__":
    lam = int(sys.argv[1])
    assert lam in (2,3)
    complete(lam)
