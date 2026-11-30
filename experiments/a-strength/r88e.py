import json, time, sys
exec(open('r88d.py').read().split("\nif __name__=='__main__':")[0])
R4=json.load(open('r81_reps.json'))
forms=list(R4[296])+[1<<10]
print('K1 =',[bin(v) for v in R4[296]])
Tc,L=coordinatise(Torig,forms); cands,C=order_zero(Tc,L)
for nu,comb,rho,pi in cands:
    if (nu,comb)==(29,208):
        Mrows=basis_for(nu,pi,rho); Tn=recoord(Tc,L,Mrows)
        t0=time.time(); st,Q=sat2(Tn,L+[-1],float(sys.argv[1]),'hard'); print(st,'%.0fs'%(time.time()-t0))
        if Q:
            ok=verify_deg(Q,Tn,L); print('verified in coordinates:',ok)
            json.dump(dict(forms=forms,nu=nu,comb=comb,Mrows=Mrows,L=L,Q=[sorted(q) for q in Q],Tn=sorted(Tn),Tc=sorted(Tc)),open('r88_hit.json','w'))
