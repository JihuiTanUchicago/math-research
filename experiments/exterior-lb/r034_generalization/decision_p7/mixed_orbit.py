"""Move a target-visible row probe between translated cubic rows."""
from mixed_slice import emit

# Ambient pure-coordinate masks of the certified slope-three, first-row probe.
SOURCE = (18, 1383, 131406)


def orbit(lam):
    for row in range(2):
        for shift in range(7):
            mapped = []
            for x in SOURCE:
                dest = 0
                for j in range(21):
                    if not (x >> j & 1):
                        continue
                    group,k = divmod(j,7)
                    if group == 0:
                        k += shift
                    elif group == 1:
                        k += row + shift
                    else:
                        k = row + lam*(5*k + shift)  # 5 is inverse to 3 modulo 7
                    dest |= 1 << (2+7*group+k%7)
                mapped.append(dest)
            yield row,mapped


def assertions(lam,target,rho,names,index,zeros):
    rows = [{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in range(2)]
    return [emit(r,ds,rows[r],rho,names,index,zeros) for r,ds in orbit(lam)]
