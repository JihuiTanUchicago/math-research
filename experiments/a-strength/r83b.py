import json, time, sys
exec(open('r83.py').read().split("\nif __name__=='__main__':")[0])
def swapS(S):
    p=[1,0,3,2,5,4]
    return dict(L=[S['L'][i] for i in p],Lm=S['Lm'],Wv=S['Wv'],D0=[S['D0'][i] for i in p],T2=S['T2'],T3=S['T3'],Tn=S['Tn'])
if __name__=='__main__':
    d=int(sys.argv[1]); Tc,L,fo,C=info(d); t0=time.time(); stats={}; alive=[]
    for comb,pi in fo:
        S=make_S(Tc,L,pi); unk,r=order1(S)
        if r is None: continue
        rr=run2(swapS(S))
        key=rr if isinstance(rr,str) else (rr[0],rr[1],rr[2])+((rr[-1]>0,) if rr[0]=='enumerated' else ())
        stats[key]=stats.get(key,0)+1
        if rr[0]=='enumerated' and rr[-1]>0: alive.append((comb,rr))
        if time.time()-t0>240: print('TIME'); break
    print('d',d,stats,'%.0fs'%(time.time()-t0)); print(alive[:5])
    json.dump(alive,open('r83_alive_%d.json'%d,'w'))
