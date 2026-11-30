import json, subprocess, time
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])
bins=json.load(open('r103_bins.json'))
def tri(m): return ''.join(str(i+1) for i in range(7) if (m>>i)&1)
rows=[]
for b in bins:
    s=tuple(b['sig'])
    if not b['reps'][0]: continue
    C=min(b['reps'],key=len); Cs=set(C)
    ldiv=sum(1 for l in range(1,128) if not pmul(Cs,{1<<i for i in range(7) if (l>>i)&1}))
    Q={m|128 for m in C}
    st,dec,dt,last=sigma_sat(Q,8,1,60,'x8c')
    o=subprocess.run(['sat/min8b','fp']+[str(m) for m in Q],capture_output=True,text=True).stdout
    cost=int(o.split()[1]); rad=int(o.split()[3])
    rows.append((s,' + '.join(tri(m) for m in C),ldiv,st,cost,rad))
    print(s,'C =',rows[-1][1],'| #linear divisors',ldiv,'| x8*C t=1:',st,'| non-product restrictions',cost,'| radical',rad,flush=True)
    if dec and ldiv==0: print('     factors: (',show(dec[0][0],8),')*(',show(dec[0][1],8),')')
json.dump(rows,open('r111_rows.json','w'))
