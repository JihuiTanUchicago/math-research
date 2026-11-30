import ctypes as C, itertools, time, re, sys
from pilot import Exterior, xor_planes, cyclic_ap, mul
lib=C.CDLL('libz3.so.4')
for name,rt,args in [('Z3_mk_config',C.c_void_p,[]),('Z3_mk_context',C.c_void_p,[C.c_void_p]),('Z3_del_config',None,[C.c_void_p]),('Z3_del_context',None,[C.c_void_p]),('Z3_eval_smtlib2_string',C.c_char_p,[C.c_void_p,C.c_char_p])]:
 f=getattr(lib,name);f.restype=rt;f.argtypes=args

def solve(n,Q,t,timeout=5000):
 e=Exterior(n);m=e.m;terms=[[] for _ in e.quarts]
 for a,b in itertools.combinations(range(m),2):
  u,v=e.pairs[a],e.pairs[b]
  if u&v:continue
  for k in range(t):terms[e.qix[u|v]] += [f'(and a{k}_{a} b{k}_{b})',f'(and a{k}_{b} b{k}_{a})']
 lines=['(set-option :timeout %d)'%timeout,'(set-option :produce-models true)','(set-logic QF_BV)']
 names=[f'{x}{k}_{j}' for k in range(t) for j in range(m) for x in 'ab']
 for name in names:lines.append(f'(declare-const {name} Bool)')
 for i,ts in enumerate(terms):
  expr='(xor '+' '.join(ts)+')';lines.append('(assert '+(expr if e.quarts[i] in Q else '(not '+expr+')')+')')
 cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg);lib.Z3_del_config(cfg)
 now=time.monotonic();res=lib.Z3_eval_smtlib2_string(ctx,('\n'.join(lines)+'\n(check-sat)').encode()).decode().strip();print('n',n,'terms',len(Q),'t',t,'status',res,'seconds',round(time.monotonic()-now,2),flush=True)
 if res=='sat':
  vals=lib.Z3_eval_smtlib2_string(ctx,('(get-value ('+' '.join(names)+'))').encode()).decode()
  d={s:v=='true' for s,v in re.findall(r'\((\w+) (true|false)\)',vals)}
  cert=[tuple(sum(1<<j for j in range(m) if d[f'{x}{k}_{j}']) for x in 'ab') for k in range(t)]
  out=set()
  for a,b in cert:out^=mul(e.decode2(a),e.decode2(b))
  assert out==Q;print('verified certificate',cert,flush=True)
 lib.Z3_del_context(ctx)
if __name__=='__main__':
 family={'xor':xor_planes,'ap':cyclic_ap}[sys.argv[1]];n=int(sys.argv[2]);print(family.__name__,flush=True);solve(n,family(n),int(sys.argv[4]) if len(sys.argv)>4 else 2,int(sys.argv[3]) if len(sys.argv)>3 else 5000)
