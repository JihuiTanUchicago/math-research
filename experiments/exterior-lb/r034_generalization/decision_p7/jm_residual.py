"""Exact Boolean residual after affine completion, with elimination provenance."""
from itertools import combinations
from functools import lru_cache
from jm_fiber import edges, shift, linear, instantiate, expand, code_target
from pathlib import Path
import ctypes as C
from ctypes.util import find_library
import json


def bits(word):
    while word:
        b=word&-word
        yield b.bit_length()-1
        word ^= b


def residual(lam,result):
    _,expr,n=result
    labels=[()]+[(i,) for i in range(1,n+1)]+list(combinations(range(1,n+1),2))
    index={m:j for j,m in enumerate(labels)}
    @lru_cache(None)
    def mul(a,b):
        w=0
        for i in bits(a):
            for j in bits(b):
                pair=tuple(sorted({v for v in (i,j) if v}))
                w^=1<<index[pair]
        return w
    # One representative per translation orbit of pure quartets.
    allq=[sum(1<<v for v in q) for q in combinations(range(2,23),4)]
    translate=[{e:shift(e,b,lam) for e in edges} for b in range(7)]
    orbit=set()
    polys={}
    ix={e:j for j,e in enumerate(edges)}
    for q in allq:
        if q in orbit:
            continue
        vs=list(bits(q))
        left=sum(1<<i for i in vs[:2])
        for table in translate:
            orbit.add(table[left]|table[q^left])
        w=0
        for a,b in combinations(vs,2):
            e=1<<a|1<<b
            for table in translate: # group inverse shifts have the same range
                w^=mul(expr[ix[table[e]]],expr[210+ix[table[q^e]]])
        polys[q]=w
    assert len(orbit)==len(allq)
    return labels,polys


def run(lam,d):
    result=linear(lam,d)
    labels,polys=residual(lam,result)
    basis={}
    order=sorted(polys,key=lambda q:polys[q].bit_count())
    for i,q in enumerate(order):
        w=polys[q]
        cert=1<<i
        while w:
            pivot=w.bit_length()-1
            if pivot==0:
                support=[order[j] for j in bits(cert)]
                value=0
                for t in support:
                    value^=polys[t]
                assert value==1
                print(lam,d,"linearized contradiction",len(support),"quartets",support,flush=True)
                return
            if pivot not in basis:
                basis[pivot]=w,cert
                break
            b,s=basis[pivot]
            w^=b
            cert^=s
    print(lam,d,"residual rank",len(basis),"linear pivots",sum(i<=result[2] for i in basis),flush=True)
    n=result[2]
    terms=["true"]+[f"t{i}" for i in range(1,n+1)]+[f"(and t{i} t{j})" for i,j in labels[n+1:]]
    lines=["(set-option :timeout 60000)"]+[f"(declare-const t{i} Bool)" for i in range(1,n+1)]
    for w,_ in basis.values():
        literals=[terms[j] for j in bits(w)]
        expr=literals[0] if len(literals)==1 else "(xor "+" ".join(literals)+")"
        lines.append("(assert (not "+expr+"))")
    lib=C.CDLL(find_library("z3"))
    for name,args,res in [("Z3_mk_config",[],C.c_void_p),("Z3_mk_context",[C.c_void_p],C.c_void_p),
        ("Z3_eval_smtlib2_string",[C.c_void_p,C.c_char_p],C.c_char_p),("Z3_del_context",[C.c_void_p],None),
        ("Z3_del_config",[C.c_void_p],None)]:
        fn=getattr(lib,name)
        fn.argtypes,fn.restype=args,res
    cfg=lib.Z3_mk_config()
    ctx=lib.Z3_mk_context(cfg)
    lib.Z3_del_config(cfg)
    def evaluate(s):
        return lib.Z3_eval_smtlib2_string(ctx,s.encode()).decode().strip()
    status=evaluate("\n".join(lines+["(check-sat)"]))
    print(lam,d,"restricted solver",status,flush=True)
    if status=="sat":
        import re
        raw=evaluate("(get-value ("+" ".join(terms[1:n+1])+"))")
        values=dict(re.findall(r"\(t(\d+) (true|false)\)",raw))
        assert len(values)==n
        params=1+sum(1<<int(j) for j,v in values.items() if v=="true")
        factors=instantiate(lam,result[0],result[1],params)
        assert expand(factors)=={sum(1<<v for v in q) for q in code_target(7,lam)}
        print("Verified SAT witness:",[(sorted(a),sorted(b)) for a,b in factors])
    lib.Z3_del_context(ctx)


if __name__=="__main__":
    import sys
    run(*map(int,sys.argv[1:]))
