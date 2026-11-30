# SAT-decide all order-two survivors of rep 682 (K1 = <u0,u1,u2,u3>), 12 values of d.
import json, time, sys
exec(open('r83.py').read().split("\nif __name__=='__main__':")[0])
_names=None
src=open('r86.py').read().split("\nif __name__=='__main__':")[0]
ns={}
exec(src,ns)
st=json.load(open('r81_q_C.json'))
free=[4,5,6,7,8,9]
t0=time.time(); stats={}; hits=[]
for rep,c,lst in st['alive']:
    d=sum(1<<free[i] for i in range(6) if (c>>i)&1)
    Tc,L,fo,C=info(d)
    pimap={comb:pi for comb,pi in fo}
    for comb,rr in lst:
        S=make_S(Tc,L,pimap[comb])
        r=ns['solve'](S['Tn'],S['L'],30,'r682')
        key=(c,r[0]); stats[key]=stats.get(key,0)+1
        if r[0]!='s UNSATISFIABLE': hits.append((c,comb,r[0],r[5])); print('NOT UNSAT',c,comb,r[0],r[5],flush=True)
        if r[1] is not None:
            json.dump(dict(c=c,comb=comb,L=S['L'],Q=[sorted(q) for q in r[1]],Tn=sorted(S['Tn'])),open('r86_hit.json','w'))
    print('d index',c,'done','%.0fs'%(time.time()-t0),flush=True)
    if time.time()-t0>250: print('TIME'); break
print(stats); print('non-UNSAT:',len(hits))
