"""Solve the five smallest patch spaces still open after the coordinate checks."""
import ctypes as C
from ctypes.util import find_library
from itertools import combinations
from pathlib import Path
import json
import re
from time import monotonic
from patch_coordinate_check import kernel_coordinates
from tangent_delta import witness
from row_lift_walk import indices, target, check
from verify import verify

def solve(forms,K,seconds,core_dir=None,staged=False):
    mapping,n=kernel_coordinates(K,forms)
    lib=C.CDLL(find_library('z3'))
    ptr=C.c_void_p
    for name,args,ret in [('Z3_mk_config',[],ptr),('Z3_mk_context',[ptr],ptr),
            ('Z3_del_config',[ptr],None),('Z3_del_context',[ptr],None),
            ('Z3_eval_smtlib2_string',[ptr,C.c_char_p],C.c_char_p)]:
        f=getattr(lib,name)
        f.argtypes=args
        f.restype=ret
    cfg=lib.Z3_mk_config()
    if core_dir:
        lib.Z3_set_param_value.argtypes=[ptr,C.c_char_p,C.c_char_p]
        lib.Z3_set_param_value(cfg,b"unsat_core",b"true")
    ctx=lib.Z3_mk_context(cfg)
    lib.Z3_del_config(cfg)
    def send(s):
        return lib.Z3_eval_smtlib2_string(ctx,s.encode()).decode().strip()
    def xor(ts):
        if not ts: return 'false'
        if len(ts)==1: return ts[0]
        return '(xor '+' '.join(ts)+')'
    names=[f'v{k}' for k in range(n)]
    setup=[f'(declare-const {v} Bool)' for v in names]
    entries={}
    for p,col in mapping.items():
        for j,linear in enumerate(col):
            initial=p in forms[j]
            if not linear:
                entries[p,j]='true' if initial else 'false'
                continue
            label=f'a{j}_{p}'
            ts=[names[k] for k in indices(linear)]
            setup.append(f'(define-fun {label} () Bool {xor(ts+(["true"] if initial else []))})')
            entries[p,j]=label
    wanted={t|(1<<r) for r in range(2) for t in target(3,r)}
    missing={2|t for t in target(3,1)[:4]}
    tests=[]
    for vs in combinations(indices(K),4):
        q=sum(1<<v for v in vs)
        terms=[]
        for u,v in combinations(vs,2):
            p=(1<<u)|(1<<v)
            for j in range(0,14,2):
                a,b=entries[p,j],entries[q^p,j+1]
                if 'false' in (a,b): continue
                terms.append(b if a=='true' else a if b=='true' else f'(and {a} {b})')
        if q in wanted: terms.append('true')
        if terms: tests.append((q,'(assert (not '+xor(terms)+'))'))
    # Send a small subproblem first. Its UNSAT core already suffices for this patch.
    try:
        if core_dir: setup.insert(0,"(set-option :produce-unsat-cores true)")
        setup.append(f'(set-option :timeout {seconds*1000})')
        assert not send('\n'.join(setup))
        if core_dir:
            declared='\n'.join(f'(declare-const h{q} Bool) (assert (=> h{q} {s[8:-1]}))' for q,s in tests)
            assert not send(declared)
            supports=[q for q,_ in tests]
            stages=[]
            if staged:
                prior=set(missing)
                for path in Path('patch-cores').glob('*.json'):
                    rows=json.loads(path.read_text())
                    if len(rows)<100: prior.update(rows)
                initial=prior.intersection(supports)
                short=sorted(tests,key=lambda t:len(t[1]))
                stages=[sorted(initial),sorted(initial|{q for q,_ in short[:150]})]
            for stage in stages+[supports]:
                result=send('(check-sat-assuming ('+' '.join(f'h{q}' for q in stage)+'))')
                print('assumed equations',len(stage),'core search',result,flush=True)
                if result=='unsat':
                    core=[int(t) for t in re.findall(r'h(\d+)',send('(get-unsat-core)'))]
                    assert core and set(core)<=set(stage)
                    Path(core_dir,f'{K}.json').write_text(json.dumps(core)+'\n')
                    print('core equations',len(core),flush=True)
                    return result
            if staged and result!='sat': return result
        batches=[[t for t in tests if t[0] in missing],[t for t in tests if t[0] not in missing]]
        for batch in batches:
            assert not send('\n'.join(s for _,s in batch))
            start=monotonic()
            status=send('(check-sat)')
            print('free',n,'added equations',len(batch),status,'seconds',round(monotonic()-start,2),flush=True)
            if status!='sat': return status
        response=send('(get-value ('+' '.join(names)+'))')
        values=re.findall(r'\(v(\d+) (true|false)\)',response)
        assert len(values)==n
        bits=sum(1<<int(k) for k,v in values if v=='true')
        out=[set(f) for f in forms]
        for p,col in mapping.items():
            for j,lin in enumerate(col):
                if (lin&bits).bit_count()%2: out[j].symmetric_difference_update([p])
        check(out,3,127)
        path=Path('patch-full.log')
        path.write_text('Verified SAT witness: '+repr([(sorted(a),sorted(b)) for a,b in zip(out[::2],out[1::2])])+'\n')
        verify(path,3)
        return 'sat'
    finally:
        lib.Z3_del_context(ctx)

if __name__=='__main__':
    import sys
    dest=None
    if '--cores' in sys.argv:
        dest=Path('patch-cores')
        dest.mkdir(exist_ok=True)
    forms=witness()
    groups=[g for g,n,zero in json.loads(Path('patch-scan-records.json').read_text()) if len(g)==2 and not zero]
    for g in groups:
        print('extra',g,flush=True)
        if solve(forms,1784894|sum(1<<i for i in g),30 if dest else 20,dest)=='sat': break
