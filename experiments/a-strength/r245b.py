exec(open('r245.py').read().split("if __name__=='__main__'")[0])
rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v))|(1<<(5+w)) for e,(v,w) in enumerate(C5)}
nm=lambda x:'+'.join(('x%d'%i if i<5 else 'u%d'%(i-5)) for i in range(10) if x>>i&1)
for k in rd('r242_C5_k3.txt'):
    if fo2(T0,n,k)[0]: print('dim3 survivor:',[nm(x) for x in k])
import collections
c=collections.Counter()
for k in rd('r242_C5_k4.txt'):
    d,r=fo(forced(T0,n,list(k)))
    if r==4:
        S=span(list(k)); c[(sum(1 for x in S if x and x<32 ), sum(1 for x in S if x and x%32==0))]+=1
print('dim4 survivors by (#pure-x forms, #pure-u forms) in K:',sorted(c.items()))
