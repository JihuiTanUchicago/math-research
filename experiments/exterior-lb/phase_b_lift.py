from pilot import *
from random import Random
import sys,time

def find_lift(n,Q,t,tries):
 r=Random(7219+37*n+t);small=Exterior(n-1);full=Exterior(n);z=1<<(n-1);Q0={q for q in Q if not q&z};T={q^z for q in Q if q&z};q=small.enc(Q0);cubic=masks(n-1,3);ix={a:i for i,a in enumerate(cubic)};target=sum(1<<ix[u] for u in T)
 start=time.monotonic();pure_success=0
 for it in range(tries):
  aa=[r.getrandbits(small.m) for _ in range(t)];cols=[]
  for a in aa:cols+=small.wedge_cols(a)
  basis,ker=columns_to_basis(cols);sol=solve(basis,q)
  if sol is None:continue
  pure_success+=1
  for k in ker:
   if r.getrandbits(1):sol^=k
  bb=[(sol>>(i*small.m))&((1<<small.m)-1) for i in range(t)]
  cols=[];af=[small.decode2(a) for a in aa];bf=[small.decode2(b) for b in bb]
  for g,f in zip(bf,af):
   for factor in [g,f]:
    for j in range(n-1):cols.append(sum(1<<ix[u] for u in mul({1<<j},factor)))
  ext=solve(columns_to_basis(cols)[0],target)
  if ext is None:continue
  cert=[];out=set();pairix={u:i for i,u in enumerate(full.pairs)}
  for i in range(t):
   a=af[i]|{z|(1<<j) for j in range(n-1) if (ext>>(2*i*(n-1)+j))&1}
   b=bf[i]|{z|(1<<j) for j in range(n-1) if (ext>>((2*i+1)*(n-1)+j))&1}
   out^=mul(a,b);cert.append((sum(1<<pairix[u] for u in a),sum(1<<pairix[u] for u in b)))
  assert out==Q;print('n',n,'t',t,'FOUND',it+1,'pure',pure_success,'seconds',round(time.monotonic()-start,2),'cert',cert,flush=True);return cert
 print('n',n,'t',t,'NOT FOUND',tries,'pure',pure_success,'seconds',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':
 family={'xor':xor_planes,'ap':cyclic_ap}[sys.argv[1]];n,t,tries=map(int,sys.argv[2:]);print(family.__name__);find_lift(n,family(n),t,tries)
