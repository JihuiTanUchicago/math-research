import ctypes as C, itertools, time, re, sys
from pilot import Exterior, xor_planes, cyclic_ap, mul
from phase_b_solver import lib
def solve_pivot(n,Q,branch,timeout):
 e=Exterior(n);m=e.m;terms=[[] for _ in e.quarts]
 for a,b in itertools.combinations(range(m),2):
  u,v=e.pairs[a],e.pairs[b]
  if u&v:continue
  for k in range(2): terms[e.qix[u|v]] += [f'(and a{k}_{a} b{k}_{b})',f'(and a{k}_{b} b{k}_{a})']
 names=[f'{x}{k}_{j}' for k in range(2) for j in range(m) for x in 'ab']
 lines=[f'(set-option :timeout {timeout})','(set-option :produce-models true)','(set-logic QF_BV)']+[f'(declare-const {s} Bool)' for s in names]
 for i,ts in enumerate(terms):
  expr='(xor '+' '.join(ts)+')';lines.append('(assert '+(expr if e.quarts[i] in Q else '(not '+expr+')')+')')
 a,b,c,d=[i for i in range(n) if min(Q)>>i&1]
 u,v=[((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))][branch];i=e.pairs.index((1<<u[0])|(1<<u[1]));j=e.pairs.index((1<<v[0])|(1<<v[1]))
 for l,true_name in [(i,'a0'),(j,'b0')]:
  for k in range(2):
   for x in 'ab':
    name=f'{x}{k}_{l}'; lines.append(f'(assert {name})' if f'{x}{k}'==true_name else f'(assert (not {name}))')
 for l in range(m):
  prev='true' if l==0 else '(and '+' '.join(f'(not (or a1_{s} b1_{s}))' for s in range(l))+')'
  lines.append(f'(assert (=> {prev} (not b1_{l})))')
  prev2='true' if l==0 else '(and '+' '.join(f'(not b1_{s})' for s in range(l))+')'
  lines.append(f'(assert (=> (and {prev2} b1_{l}) (not a1_{l})))')
 cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg);lib.Z3_del_config(cfg)
 now=time.monotonic();res=lib.Z3_eval_smtlib2_string(ctx,('\n'.join(lines)+'\n(check-sat)').encode()).decode().strip();print('n',n,'branch',branch,'status',res,'seconds',round(time.monotonic()-now,2),flush=True)
 if res=='sat':
  vals=lib.Z3_eval_smtlib2_string(ctx,('(get-value ('+' '.join(names)+'))').encode()).decode();dd={s:v=='true' for s,v in re.findall(r'\((\w+) (true|false)\)',vals)}
  cert=[tuple(sum(1<<j for j in range(m) if dd[f'{x}{k}_{j}']) for x in 'ab') for k in range(2)]
  out=set()
  for a,b in cert:out^=mul(e.decode2(a),e.decode2(b))
  assert out==Q;print('verified certificate',cert,flush=True)
 lib.Z3_del_context(ctx);return res
if __name__=='__main__':
 f={'ap':cyclic_ap,'xor':xor_planes}[sys.argv[1]];n=int(sys.argv[2]);b=int(sys.argv[3]);solve_pivot(n,f(n),b,int(sys.argv[4]))
