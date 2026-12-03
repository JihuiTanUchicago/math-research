"""Check the actual SMT coefficient expressions by independent forward wedge expansion."""
import ctypes as C
from ctypes.util import find_library
from pathlib import Path
from random import Random
import json
from compare_check import pairs
from measure_quotient_row import forms
from quotient_row import emit,images,terms

def check():
    lib=C.CDLL(find_library("z3"))
    for name,args,result in [("Z3_mk_config",[],C.c_void_p),("Z3_mk_context",[C.c_void_p],C.c_void_p),
            ("Z3_del_config",[C.c_void_p],None),("Z3_del_context",[C.c_void_p],None),
            ("Z3_eval_smtlib2_string",[C.c_void_p,C.c_char_p],C.c_char_p)]:
        fn=getattr(lib,name);fn.argtypes=args;fn.restype=result
    rng=Random(7303);probes=json.loads(Path("quotient-row-seed.json").read_text()); total=0;failed=0
    for rho in range(8,15):
        for lam in (2,3):
            for mode in range(3):
                ww=[[rng.getrandbits(253) for _ in range(2)] for _ in range(7)]
                if mode==0: ww=[[0,0] for _ in range(7)]
                if mode==1: ww=[ww[0]]*7
                names={s:[["true" if word[j]>>k&1 else "false" for k in range(253)] for word in ww] for j,s in enumerate("ab")}
                prog=emit(probes,lam,rho,names,{p:i for i,p in enumerate(pairs)})
                cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg);lib.Z3_del_config(cfg)
                try:
                    expected=terms(images(forms([[hex(v) for v in pair] for pair in ww],rho)),lam)
                    exprs=[s[8:-1] for s in prog if s.startswith("(assert ")]
                    code=[s for s in prog if not s.startswith("(assert ")]+["(simplify "+s+")" for s in exprs]
                    actual=lib.Z3_eval_smtlib2_string(ctx,"\n".join(code).encode()).decode().split()
                    assert actual==[str(m not in expected).lower() for m in probes]
                    total+=len(actual);failed+=actual.count("false")
                finally: lib.Z3_del_context(ctx)
    print(total,"individual SMT polarities verified;",failed,"false;",total-failed,"true")
if __name__=="__main__": check()
