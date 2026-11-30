import sys,itertools,collections
exec(open('r247.py').read().split("\nif __name__=='__main__'")[0])
def crank(C):
    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    ok,null,_=solve_aff([enc(c) for c in C],0); return len(C)-len(null)
rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
tab=collections.Counter()
for k in rd('r242_C5_k4.txt'):
    r=crank(forced(T0,n,list(k))); a,s=second4(T0,n,list(k)); tab[(r,'FO pass' if a else 'FO fail','SO pass' if s else 'SO fail')]+=1
for key,v in sorted(tab.items()): print(key,v)
t3=collections.Counter(crank(forced(T0,n,list(k))) for k in rd('r242_C5_k3.txt')); print('dim-3 killers by rank of forced quadrics:',sorted(t3.items()))
