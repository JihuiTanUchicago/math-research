# Round 45: exact strength-1 tests on small tagged triple systems Q_T = sum y_t * t.
import itertools
exec(open('r42.py').read().split("tests=")[0])
def QT(n,T):
    Q=set()
    for k,t in enumerate(T): Q^={(1<<t[0])|(1<<t[1])|(1<<t[2])|(1<<(n+k))}
    return Q,n+len(T)
cases={'two triples sharing a pair (nu=1)':(4,[(0,1,2),(0,1,3)]),
 'all 4 triples on 4 points (nu=1)':(4,list(itertools.combinations(range(4),3))),
 'triangle of triples 123,145,246 (nu=1)':(6,[(0,1,2),(0,3,4),(1,3,5)]),
 'two triples sharing a point (nu=1)':(5,[(0,1,2),(0,3,4)])}
for name,(n,T) in cases.items():
    Q,N=QT(n,T); res,d=strength1(Q,N)
    print(name,'| N',N,'ann dim',d,'| strength 1:',res,flush=True)
