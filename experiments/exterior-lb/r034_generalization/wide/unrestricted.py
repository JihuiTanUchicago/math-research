# Full 17-variable equations; slice support right inverses.
import ctypes as C,itertools,time,re
from itertools import combinations
n=17;p=5;t=5
pairs=[(1<<a)|(1<<b) for a,b in combinations(range(n),2)];qs=[sum(1<<i for i in a) for a in combinations(range(n),4)];qi={q:i for i,q in enumerate(qs)}
Q={(1<<a)|(1<<(2+b))|(1<<(7+(a+b)%5))|(1<<(12+(a+2*b)%5)) for a in range(2) for b in range(5)}
terms=[[] for q in qs];names=[[f'v{k}_{i}' for i in range(len(pairs))] for k in range(2*t)]
for i,j in combinations(range(len(pairs)),2):
 if pairs[i]&pairs[j]:continue
 for k in range(t):terms[qi[pairs[i]|pairs[j]]]+=[f'(and {names[2*k][i]} {names[2*k+1][j]})',f'(and {names[2*k][j]} {names[2*k+1][i]})']
lines=['(set-option :timeout 15000)','(set-logic QF_BV)']+[f'(declare-const {x} Bool)' for a in names for x in a]
for q,ts in zip(qs,terms):
 e='(xor '+' '.join(ts)+')';lines.append('(assert '+(e if q in Q else '(not '+e+')')+')')
for k in range(1,2*t):lines.append(f'(assert (not {names[k][0]}))')
for a in range(2):
 kept=[i for i,q in enumerate(pairs) if not q&(1<<(1-a))]
 inv=[[f'i{a}_{j}_{k}' for k in range(2*t)] for j in kept]
 lines += [f'(declare-const {v} Bool)' for row in inv for v in row]
 for h in range(2*t):
  for k in range(2*t):
   e='(xor '+' '.join(f'(and {names[h][j]} {row[k]})' for j,row in zip(kept,inv))+')';lines.append('(assert '+(e if h==k else '(not '+e+')')+')')
lib=C.CDLL('libz3.so.4')
for name,rt,args in [('Z3_mk_config',C.c_void_p,[]),('Z3_mk_context',C.c_void_p,[C.c_void_p]),('Z3_del_config',None,[C.c_void_p]),('Z3_del_context',None,[C.c_void_p]),('Z3_eval_smtlib2_string',C.c_char_p,[C.c_void_p,C.c_char_p])]:
 f=getattr(lib,name);f.restype=rt;f.argtypes=args
cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg);lib.Z3_del_config(cfg)
now=time.monotonic();r=lib.Z3_eval_smtlib2_string(ctx,('\n'.join(lines)+'\n(check-sat)').encode()).decode().strip();print('unrestricted n',n,'target terms',len(Q),'t',t,'status',r,'seconds',round(time.monotonic()-now,2),flush=True)
if r=='sat':
 v=lib.Z3_eval_smtlib2_string(ctx,('(get-value ('+' '.join(sum(names,[]))+'))').encode()).decode();d={s:a=='true' for s,a in re.findall(r'\((\w+) (true|false)\)',v)};F=[{q for q,s in zip(pairs,row) if d[s]} for row in names];R=set()
 for a,b in zip(F[::2],F[1::2]):
  for x in a:
   for y in b:
    if not x&y:R^={x|y}
 assert R==Q;print('certificate',F)
lib.Z3_del_context(ctx)
