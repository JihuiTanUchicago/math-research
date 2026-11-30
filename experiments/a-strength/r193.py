import sys,json,subprocess,itertools
sys.argv=['r192.py','prism','none']
exec(open('r192.py').read())
edges=G['prism']; nv=6; ne=9; n=15
H=json.load(open('r192_prism_hits.json')); print('hits stored',len(H))
Sm,h,nn=H[0]
for S,Q,cols,F,ab in setup(nv,edges):
    if sorted(S)[1:]==Sm: break
N,slots,T=instance(Q,ab+[nn],h,ne,nv)
open('sat/c_r193.q','w').write('%d '%N+' '.join(map(str,slots))+' %d '%len(T)+' '.join(map(str,T))+'\n')
o=subprocess.run(['sat/cdcl4','-q','sat/c_r193.q','10'],capture_output=True,text=True).stdout
print([l for l in o.split('\n') if l.startswith('s ')])
vl=' '.join(l[1:] for l in o.split('\n') if l.startswith('v')); bits=vl.split()
pairs=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(pairs)
val=[c=='1' for c in bits[0]]
Qd=[{pairs[k] for k in range(nq) if val[nq*i+k]} for i in range(6)]
def mul(P,R):
    out=set()
    for a in P:
        for b in R:
            if not a&b: out^={a|b}
    return out
Lsum=set()
for i in range(6): Lsum^=mul({1<<slots[i]},Qd[i])
Ssum=set()
for i in range(3): Ssum^=mul(Qd[2*i],Qd[2*i+1])
print('(L) holds:',Lsum==set(T),'| (S) holds:',len(Ssum)==0)
nm=['y%d'%i if i<3 else 'z%d'%i for i in range(9)]+['L%d'%i for i in range(3)]+['w%d'%i for i in range(3)]
def show(P): return ' + '.join(''.join(nm[i] for i in range(n) if m>>i&1) for m in sorted(P)) or '0'
print('K_U masks',Sm,'forced basis',ab,'n',nn)
for i in range(3): print('pair',i,': (a',nm[slots[2*i]],'+',show(Qd[2*i]),') (a',nm[slots[2*i+1]],'+',show(Qd[2*i+1]),')')
