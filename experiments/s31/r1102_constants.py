# Round 1102: explicit constants in the Clique corollaries of R245/R246, computed in log2 scale (exact integers for N, L).
import math
def lg(x): return math.log2(x) if x < 2**1000 else (x.bit_length() - 1) + math.log2(x >> (x.bit_length() - 53)) - 52
rows = []
for k in range(4, 1001, 2):
    T = 2 ** k; r = 2 ** (k // 2); L = r // k
    if L < 1: continue
    N = 2 * r + k * (2 * L + 1); M = N * (N - 1) // 2
    num = T - 2 * (k + 1) ** 2
    if num <= 0: continue
    lgG = 0.5 * lg(L) + lg(num) - lg(6 * k ** 2 * (k + 1) ** 2)
    lgW = lg(L) + lg(num) - math.log2(6) - 1.5 * math.log2(k) - 2 * math.log2(k + 1)
    lN = lg(N); lM = lg(M)
    cg = lgG + 4.5 * math.log2(lN) - 2.5 * lN; cw = lgW + 4.5 * math.log2(lN) - 3 * lN
    rows.append((k, lN, lgG, lgW, cg, cw, lgG - lM, lgW - lM, lgG - lN))
out = []
for k, lN, g, w, cg, cw, gm, wm, gn in rows[:6] + rows[-2:]:
    out.append(f"k={k}: log2 N={lN:.2f}, log2(gate bound)={g:.2f}, log2(wire bound)={w:.2f}, log2(c_g)={cg:.3f}, log2(c_w)={cw:.3f}")
sel = [r for r in rows if r[0] >= 20]
out.append(f"min over even k in [20, 1000]: c_g = gates*log2(N)^4.5/N^2.5 >= 2^{min(r[4] for r in sel):.3f}; c_w = wires*log2(N)^4.5/N^3 >= 2^{min(r[5] for r in sel):.3f}")
fn = next((r for r in rows if r[8] > 0), None); fg = next((r for r in rows if r[6] > 0), None); fw = next((r for r in rows if r[7] > 0), None)
out.append(f"gate bound > N first at k = {fn[0]} (log2 N = {fn[1]:.1f}); gate bound > M first at k = {fg[0] if fg else None} (log2 N = {fg[1]:.1f})" if fg else f"gate bound > N first at k={fn[0]}; never > M for k <= 1000")
out.append(f"wire bound > M first at k = {fw[0]} (log2 N = {fw[1]:.1f})" if fw else "wire bound never > M for k <= 1000")
print("\n".join(out)); open('r1102_out.txt', 'w').write("\n".join(out) + "\n")
