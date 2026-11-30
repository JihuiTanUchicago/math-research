import sys, json, time, collections
exec(open('r107b.py').read().split("Q={int(x)")[0])
idx=int(sys.argv[1]); c=json.load(open('r108_res.json'))[idx][0]; Q=set(c); t0=time.time(); st=collections.Counter(); bad=None
start=int(sys.argv[2]) if len(sys.argv)>2 else 1
for l in range(start,512):
    R=restrict(Q,l,9)
    if not R: st['zero']+=1; continue
    s,dec,dt,last=sigma_sat(R,8,1,30,'m9r%d'%idx); st[s]+=1
    if s!='s SATISFIABLE': bad=(l,s); break
    if time.time()-t0>255: print('TIME at l',l); break
print('candidate',idx,'size',len(c),dict(st),'first non-product restriction:',bad,'last l',l,flush=True)
print('Q =',' + '.join(''.join('x%d'%(i+1) for i in range(9) if (m>>i)&1) for m in sorted(Q)))
