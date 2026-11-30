import sys, json, time, collections
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])
def restrict(Q,l,n):
    p=l.bit_length()-1; r=l^(1<<p); out=set()
    for m in Q:
        if not (m>>p)&1: out^={m}
        else:
            base=m^(1<<p)
            for b in range(n):
                if (r>>b)&1 and not (base>>b)&1: out^={base|(1<<b)}
    return {(m&((1<<p)-1))|((m>>(p+1))<<p) for m in out}
Q={int(x) for x in sys.argv[2:]}; t0=time.time(); st=collections.Counter(); bad=[]
for l in range(1,512):
    R=restrict(Q,l,9)
    if not R: st['zero']+=1; continue
    s,dec,dt,last=sigma_sat(R,8,1,float(sys.argv[1]),'m9r'); st[s]+=1
    if s!='s SATISFIABLE': bad.append((l,s))
    if time.time()-t0>250: print('TIME at l',l); break
print(dict(st)); print('restrictions not shown to be products:',bad[:10],len(bad))
print('Q =',' + '.join(''.join('x%d'%(i+1) for i in range(9) if (m>>i)&1) for m in sorted(Q)))
