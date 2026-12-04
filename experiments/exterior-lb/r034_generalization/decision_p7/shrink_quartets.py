"""Shrink a recorded quartet core with SMT assumptions; every accepted deletion needs UNSAT."""
import ctypes as C
from ctypes.util import find_library
from pathlib import Path
import json
from patch_refute import equations,reduce_system
from row_lift_walk import indices
from tangent_delta import witness
from time import monotonic

def shrink(k,source,out):
    masks=sorted(set(json.loads(Path(source).read_text())))
    lib=C.CDLL(find_library('z3'))
    ptr=C.c_void_p
    for name,args,ret in [('Z3_mk_config',[],ptr),('Z3_mk_context',[ptr],ptr),
            ('Z3_del_config',[ptr],None),('Z3_del_context',[ptr],None),
            ('Z3_eval_smtlib2_string',[ptr,C.c_char_p],C.c_char_p)]:
        f=getattr(lib,name);f.argtypes=args;f.restype=ret
    cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg);lib.Z3_del_config(cfg)
    def send(s): return lib.Z3_eval_smtlib2_string(ctx,s.encode()).decode().strip()
    from patch_coordinate_check import kernel_coordinates
    forms=witness()
    mapping,n=kernel_coordinates(k,forms)
    from row_lift_walk import target
    wanted={1<<r|t for r in range(2) for t in target(3,r)}
    def xor(xs): return 'false' if not xs else xs[0] if len(xs)==1 else '(xor '+' '.join(xs)+')'
    lines=['(set-option :produce-unsat-cores true)','(set-option :timeout 1500)']
    lines.extend(f'(declare-const v{i} Bool)' for i in range(n))
    for p,col in mapping.items():
        for j,a in enumerate(col):
            xs=[f'v{i}' for i in indices(a)]+(['true'] if p in forms[j] else [])
            lines.append(f'(define-fun a{p}_{j} () Bool {xor(xs)})')
    for q in masks:
        xs=[f'(and a{p}_{j} a{q^p}_{j+1})' for p in mapping if p&q==p for j in range(0,14,2)]
        expr=xor(xs)
        if q not in wanted: expr=f'(not {expr})'
        lines.append(f'(declare-const h{q} Bool) (assert (=> h{q} {expr}))')
    assert not send('\n'.join(lines))
    import re
    def test(proposed):
        r=send('(check-sat-assuming ('+' '.join(f'h{q}' for q in proposed)+'))')
        if r!='unsat': return None
        c={int(v) for v in re.findall(r'h(\d+)',send('(get-unsat-core)'))}
        assert c and c<=set(proposed)
        return sorted(c)
    try:
        best=masks
        for parts in (4,8,16,32,len(masks)):
            snapshot=best.copy()
            for i in range(min(parts,len(snapshot))):
                omit=set(snapshot[i::parts])
                if omit.isdisjoint(best): continue
                new=test([q for q in best if q not in omit])
                if new is not None:
                    best=new
                    Path(out).write_text(json.dumps(best)+'\n')
                    print('retained',len(best),flush=True)
            if len(best)<24: break
        Path(out).write_text(json.dumps(best)+'\n')
        print('initial',len(masks),'final',len(best))
    finally: lib.Z3_del_context(ctx)

if __name__=='__main__': shrink(3898686,'triple-cores/3898686.json','reduced-3898686.json')
