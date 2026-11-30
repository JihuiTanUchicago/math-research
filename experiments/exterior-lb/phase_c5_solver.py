from phase_b_solver import *
from pilot import *
from itertools import product
def run(mode, timeout):
 n=12;t=3;e=Exterior(n);Q={sum(1<<(3*i+v) for i,v in enumerate((a,b,(a+b)%3,(a+2*b)%3))) for a,b in product(range(3),repeat=2)}
 if mode.startswith('fourier'):
  images=[{1<<(3*g+i) for i in s} for g in range(4) for s in [(0,1,2),(0,1),(0,2)]]
  R=set()
  for q in Q:
   r={0}
   for j in indices(q):r=mul(r,images[j])
   R^=r
  Q=R
 pairs=e.pairs
 if mode.endswith('bipartite'):
  allowed=[i for i,q in enumerate(pairs) if len({(j//3)%2 for j in indices(q)})==2]
 else:allowed=list(range(len(pairs)))
 names=[f'{x}{k}_{j}' for j in allowed for k in range(t) for x in 'ab'];terms=[[] for _ in e.quarts]
 for a,b in combinations(allowed,2):
  u,v=pairs[a],pairs[b]
  if u&v:continue
  for k in range(t):terms[e.qix[u|v]] += [f'(and a{k}_{a} b{k}_{b})',f'(and a{k}_{b} b{k}_{a})']
 lines=[f'(set-option :timeout {timeout})','(set-option :produce-models true)','(set-logic QF_BV)']+[f'(declare-const {s} Bool)' for s in names]
 for i,ts in enumerate(terms):
  if not ts:
   assert e.quarts[i] not in Q;continue
  expr='(xor '+' '.join(ts)+')';lines.append('(assert '+(expr if e.quarts[i] in Q else '(not '+expr+')')+')')
 for k in range(t):
  lines.append(f'(assert (not b{k}_{allowed[0]}))')
  if k:lines.append(f'(assert (not a{k}_{allowed[0]}))')
 if mode=='slice-full':
  for g in range(4):
   for v in range(3):
    kill=sum(1<<(3*g+w) for w in range(3) if w!=v)
    kept=[i for i in allowed if not pairs[i]&kill]
    for c in range(1,64):
     es=[]
     for i in kept:
      bits=[f'{x}{k}_{i}' for k in range(t) for j,x in enumerate('ab') if c>>(2*k+j)&1]
      es.append(bits[0] if len(bits)==1 else '(xor '+' '.join(bits)+')')
     lines.append('(assert (or '+' '.join(es)+'))')
 cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg);lib.Z3_del_config(cfg)
 now=time.monotonic();res=lib.Z3_eval_smtlib2_string(ctx,('\n'.join(lines)+'\n(check-sat)').encode()).decode().strip();print(mode,'terms',len(Q),'allowed',len(allowed),'t',t,res,'seconds',round(time.monotonic()-now,2),flush=True)
 if res=='sat':
  vals=lib.Z3_eval_smtlib2_string(ctx,('(get-value ('+' '.join(names)+'))').encode()).decode();d={s:v=='true' for s,v in re.findall(r'\((\w+) (true|false)\)',vals)}
  cert=[tuple(sum(1<<j for j in allowed if d[f'{x}{k}_{j}']) for x in 'ab') for k in range(t)]
  out=set()
  for a,b in cert:out^=mul(e.decode2(a),e.decode2(b))
  assert out==Q;print('verified certificate',cert,flush=True)
 lib.Z3_del_context(ctx)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]))
