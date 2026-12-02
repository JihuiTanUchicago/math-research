"""Check the emitted SMT expressions against independently expanded four-forms."""
import ctypes as C
from ctypes.util import find_library
from itertools import combinations
from pathlib import Path
from random import Random
import json
from contracted_probe import expression
from compare_isotropic import emit_triple

pairs=list(combinations(range(23),2))
pair_index={edge:i for i,edge in enumerate(pairs)}
pair_masks=[(1<<i)|(1<<j) for i,j in pairs]


def expand(model):
    forms=[]
    out=set()
    for pair in model:
        a,b=([mask for i,mask in enumerate(pair_masks) if int(word,16)>>i&1] for word in pair)
        for x in a:
            for y in b:
                if not x&y:
                    out.symmetric_difference_update({x|y})
        forms.extend([a,b])
    return forms,out


def support(abc):
    choices=[[1<<i for i in range(23) if a>>i&1] for a in abc]
    f=set()
    for a in choices[0]:
        for b in choices[1]:
            for c in choices[2]:
                if a!=b and b!=c and a!=c:
                    f.symmetric_difference_update({a|b|c})
    return f


def observed(form,f):
    out=0
    for q in form:
        m=q
        while m:
            b=m&-m
            if (q^b) in f:
                out^=b
            m^=b
    return out


def target(lam):
    return {sum(1<<v for v in (r,2+i,9+(r+i)%7,16+(r+lam*i)%7))
            for r in (0,1) for i in range(7)}


def simplifier():
    lib=C.CDLL(find_library('z3'))
    for name,args,res in [('Z3_mk_config',[],C.c_void_p),
        ('Z3_mk_context',[C.c_void_p],C.c_void_p),
        ('Z3_eval_smtlib2_string',[C.c_void_p,C.c_char_p],C.c_char_p),
        ('Z3_del_config',[C.c_void_p],None),('Z3_del_context',[C.c_void_p],None)]:
        fun=getattr(lib,name)
        fun.argtypes,fun.restype=args,res
    cfg=lib.Z3_mk_config()
    ctx=lib.Z3_mk_context(cfg)
    lib.Z3_del_config(cfg)
    def check(expr):
        return lib.Z3_eval_smtlib2_string(ctx,("(simplify "+expr+")").encode()).decode().strip()
    return check,lambda:lib.Z3_del_context(ctx)


def check_emitter():
    check,close=simplifier()
    rng=Random(317)
    cases=0
    for file in ("compare-control2","compare-common","compare-triple","compare-contracted"):
        model=json.loads(Path(file+".jsonl").read_text().splitlines()[-1])
        forms,quartic=expand(model)
        names={side:[["true" if int(pair[k],16)>>j&1 else "false" for j in range(len(pairs))]
                     for pair in model] for k,side in enumerate(("a","b"))}
        for abc in ([4,512,65536], [4,4,128], *[[rng.randrange(1,1<<21)<<2 for _ in range(3)] for _ in range(6)]):
            f=support(abc)
            expected=observed(quartic,f)
            eq=expression(abc,names,pair_index,{"false"})
            assert check(f"(= {eq} (_ bv{expected} 23))")=="true"
            if f:
                clause=emit_triple(abc,names["a"]+names["b"],pair_index,{"false"})
                survives=any(sum((m|v) in f for m in form if not m&v)%2
                             for form in forms for v in (1<<i for i in range(2,23)))
                assert check(clause[8:-1])==str(survives).lower()
            cases+=1
    close()
    print("independent expanded-quartic / SMT bit-vector comparisons",cases)


def audit_contracted():
    name="compare-contracted"
    log=Path(name+".log").read_text().splitlines()
    candidates=[json.loads(s) for s in Path(name+".jsonl").read_text().splitlines()]
    cuts=[]
    pos=0
    pending=None
    checks=0
    for line in log:
        if line.startswith("isotropic directions "):
            pending=support(list(map(int,line.split()[2:])))
        if not line.startswith("image_rank "):
            continue
        _,quartic=expand(candidates[pos])
        for f,rhs in cuts:
            assert observed(quartic,f)==rhs
            checks+=1
        if pending is not None:
            assert pending==set(map(int,line.split()[-1].split(",")))
            rhs=observed(target(3),pending)
            assert rhs and observed(quartic,pending)!=rhs
            cuts.append((pending,rhs))
            pending=None
        pos+=1
    assert pos==len(candidates)
    print("contracted candidates",pos,"exact vector cuts",len(cuts),"previous vector equalities verified",checks)


if __name__=="__main__":
    check_emitter()
    audit_contracted()
