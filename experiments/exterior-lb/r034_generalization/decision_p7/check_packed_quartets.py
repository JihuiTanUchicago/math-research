"""Symbolically compare emitted vector assertions with disjoint-pair multiplication."""
import ctypes
from ctypes.util import find_library
from itertools import combinations
from packed_quartets import PackedQuartets


def check():
    n = 7
    pairs = list(combinations(range(n),2))
    index = {pair:i for i,pair in enumerate(pairs)}
    names = {s:[[f"{s}{i}_{j}" for j in range(len(pairs))] for i in range(2)] for s in "ab"}
    # Construct the scalar coefficient sums by enumerating original monomial products.
    masks = [sum(1<<v for v in pair) for pair in pairs]
    db = {}
    for i in range(2):
        for j,u in enumerate(masks):
            for k,v in enumerate(masks):
                if not u&v:
                    db.setdefault(u|v,[]).append(f"(and {names['a'][i][j]} {names['b'][i][k]})")
    z = ctypes.CDLL(find_library("z3"))
    ptr = ctypes.c_void_p
    for name,args,result in [("Z3_mk_config",[],ptr),("Z3_mk_context",[ptr],ptr),
                             ("Z3_del_config",[ptr],None),("Z3_del_context",[ptr],None),
                             ("Z3_eval_smtlib2_string",[ptr,ctypes.c_char_p],ctypes.c_char_p)]:
        routine=getattr(z,name)
        routine.argtypes=args
        routine.restype=result
    for sparse in (False,True):
        zeros={row[j] for rows in names.values() for i,row in enumerate(rows)
               for j in range(len(pairs)) if sparse and (j+2*i)%3==0}
        p=PackedQuartets(n,names,index,zeros)
        cfg=z.Z3_mk_config()
        ctx=z.Z3_mk_context(cfg)
        z.Z3_del_config(cfg)
        def eval_smt(lines):
            return z.Z3_eval_smtlib2_string(ctx,"\n".join(lines).encode()).decode().strip()
        try:
            init=["(set-option :timeout 10000)"]
            init += [f"(declare-const {b} Bool)" for rows in names.values() for row in rows for b in row]
            init += [f"(assert (not {b}))" for b in sorted(zeros)]
            assert not eval_smt(init+p.definitions())
            groups = [[q] for q in sorted(db)]
            groups += [sorted(db)[::2], sorted(db)[1::3],sorted(db)]
            for order in ("prefix","greedy"):
                p.order = order
                checks = 0
                for group in groups:
                    covered = []
                    parts = p.groups(group)
                    for (triple,lanes),line in zip(parts.items(),p.assertions(group),strict=True):
                        keys = [sum(1<<v for v in triple)+(1<<m)
                                for m in range(n) if lanes>>m&1]
                        covered.extend(keys)
                        scalars=["(not (xor "+" ".join(db[q])+"))" for q in keys]
                        a="(and "+" ".join(scalars)+")"
                        b=line[len("(assert "):-1]
                        result=eval_smt(["(push)",f"(assert (xor {a} {b}))","(check-sat)","(pop)"])
                        assert result=="unsat",(order,triple,result)
                        checks += 1
                    assert sorted(covered)==sorted(group)
                print(order,"forced zero bits",len(zeros),"group equivalences checked",checks, flush=True)
        finally:
            z.Z3_del_context(ctx)


if __name__=="__main__":
    check()
