import sys,itertools,collections,subprocess
exec(open('r247.py').read().split("\nif __name__=='__main__'")[0])
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
v=lambda *a: sum(1<<i for i in a)
reps=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
names=['x0,u2,u4','x0+u0,u2,u4','x0+u0+u1,u2,u4','u0,u1,u3 (cover)','u0,u1+u2,u3']
fidx={}; 
for m in range(128):
    if bin(m).count('1')==4: fidx[m]=len(fidx)
for name,K in zip(names,reps):
    C=[{t>>3 for t in c} for c in forced(T0,n,K)]
    prods=[pm(C[0],C[1]),pm(C[0],C[2]),pm(C[1],C[2])]; row=[]
    for code in range(1,8):
        P=set()
        for k in range(3):
            if code>>k&1: P^=prods[k]
        mask=sum(1<<fidx[t] for t in P)
        out=subprocess.run(['sat/fact',str(mask)],capture_output=True,text=True).stdout.split()
        row.append((code,int(out[0])))
    print(name,'| quadric sizes',[len(c) for c in C],'| pi_11 code (bits: c1c2, c1c3, c2c3) -> number of a_1 with a factorization:',row,flush=True)
