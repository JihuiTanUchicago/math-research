import sys,subprocess,os,collections,time,itertools
exec(open('r219.py').read().split("if __name__")[0])
V=F(('V',))
def check(n,slots,T,tag,tl=60):
    # independent encoding (python) -> cdclp with proof -> rup checker
    slots2=[s if s>=0 else -1 for s in slots]; classes=[None if s==-2 else V for s in slots]
    cnf='sat/v%s.cnf'%tag; prf='sat/v%s.prf'%tag
    encode(n,['V']*n,slots2,classes,T,cnf)
    env=dict(os.environ,PROOF=prf)
    o=subprocess.run(['sat/cdclp',cnf,str(tl)],capture_output=True,text=True,env=env).stdout
    res=([l for l in o.split('\n') if l.startswith('s ')] or ['none'])[0]
    if res!='s UNSATISFIABLE': return res,None
    c=subprocess.run(['sat/rup',cnf,prf],capture_output=True,text=True).stdout.strip()
    return res,c
if __name__=='__main__':
    # tests of the checker itself
    n=6; T=[(1<<0)|(1<<2)|(1<<3),(1<<1)|(1<<4)|(1<<5)]          # K2 + K2
    print('K2+K2 in 1 pair (u0,u2):',check(n,[2,4],T,'t1'))
    print('K2+K2 in 2 slices:',check(n,[2,-2,4,-2],T,'t2'))
    # corrupted proof must fail: take the C5 2-pair instance with cover forms
    C5=[(i,(i+1)%5) for i in range(5)]; n=10; T=[(1<<e)|(1<<(5+v))|(1<<(5+w)) for e,(v,w) in enumerate(C5)]
    r=check(n,[5,7,8,-1],T,'t3'); print('C5, 2 pairs, forms (u0,u2),(u3,-):',r)
    L=open('sat/vt3.prf').read().split('\n'); print('proof lines',len(L))
    open('sat/vt3bad.prf','w').write('\n'.join(L[len(L)//2:]))
    print('corrupted proof (first half removed):',subprocess.run(['sat/rup','sat/vt3.cnf','sat/vt3bad.prf'],capture_output=True,text=True).stdout.strip())
    open('sat/vt3bad2.prf','w').write('1 0\n-1 0\n0\n')
    print('bogus proof:',subprocess.run(['sat/rup','sat/vt3.cnf','sat/vt3bad2.prf'],capture_output=True,text=True).stdout.strip())
