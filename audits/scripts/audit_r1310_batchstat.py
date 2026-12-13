# Audit run 196: summary of batches written by audit_r1310_r1311_g2_tail.c (one output line per batch).
# usage: for sd in $(seq 1001 1200); do ./g2tail 60 8000 5 $sd 35 355; done > batches.out; python3 audit_r1310_batchstat.py batches.out
import re,sys,statistics as st
m=[];se=[];ra=[]
for l in open(sys.argv[1]):
    g=re.search(r'N\*E\[tail\]=(-?[\d.]+) \(se ([\d.]+)\).*signed/abs=(-?[\d.]+)',l)
    if g: m.append(float(g.group(1)));se.append(float(g.group(2)));ra.append(float(g.group(3)))
m2=sorted(m)
print(f"{len(m)} batches of 8000: mean of batch values {st.mean(m):.1f}, sd of batch values {st.pstdev(m):.1f}; reported se per batch: median {st.median(se):.1f}, min {min(se):.1f}, max {max(se):.1f}")
print(f"min {m2[0]:.1f}, 5% {m2[len(m)//20]:.1f}, median {st.median(m):.1f}, 95% {m2[-len(m)//20-1]:.1f}, max {m2[-1]:.1f}; batches <= -232.5: {sum(x<=-232.5 for x in m)}; batches with |value| >= 5 reported se: {sum(abs(x)>=5*s for x,s in zip(m,se))}; >= 3 se: {sum(abs(x)>=3*s for x,s in zip(m,se))}")
print(f"signed/abs: min {min(ra):.3f}, max {max(ra):.3f}; batches <= -0.37: {sum(x<=-0.37 for x in ra)}")
