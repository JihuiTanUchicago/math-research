/* Second AI audit, run 331 (pass 2 of row 26c-21ad): exhaustive test of the auditor Lemmas C and D of run 176
   (proofs/SLICE_STRENGTH_FQ_CLAUDE.md, Auditor revision of run 176) on ABSTRACT cycles, written from the
   statements only.
   Model. A cycle v_0, g_1, v_1, ..., g_k, v_k closed by the rank-2 group p (cells y at v_0, x at v_k).
   Coordinates 0..d-1; p has SDR index i = 0 and case {0, j}; g_m has SDR index m (1 <= m <= k); coordinates
   > k are indices of groups off the cycle. Each vertex carries a "free" 0/1 vector F[v] (Lemma C: the b-vector
   of a shared b-value, groups of type c; Lemma D: the c-vector of a shared c-value, groups of type b). Each
   cell of g_m has a "pinned" vector supported on {m} (one bit: s_m for the cell at v_{m-1}, t_m for the cell
   at v_m). p: F[0], F[k] inside {0, j}; pinned vectors Py, Px inside {0, j}.
   Only the rules of the cycle groups and of p are imposed (case zeroing, diagonal carrier, off-diagonal
   pairing); pinned values are private. Every reduced solution containing such a cycle restricts to a solution
   of this model, so a statement true for all model solutions is true for all reduced solutions.
   mode C: nothing else. Checked: (1) j <= k (q on the cycle); (2) no vanishing cell => k = 1;
           (3) forced groups (one vanishing cell) all point the same way.
   mode D: cross-type contact: Px = e_j exactly (b_x = b_w, w a non-vanishing cell of q of type b); if q = g_j
           is on the cycle, w is one of its two cells (both tried), non-vanishing. Checked: every solution has
           either w at v_k (excluded in a linear support: w and x would share both values) or
           (k = 1, no vanishing cell, w at v_0).
   Control: compile with -DNOPAIR (pairing rule of the cycle groups dropped): violations must appear.
   Usage: prog mode k d j */
#include <stdio.h>
#include <stdlib.h>
int k, d, j, mode; unsigned F[16]; int s[16], t[16]; unsigned Px, Py; int wpos;
long long nsol, n_novan, n_fwd, n_bwd, n_both, viol1, viol2, viol3, violD, n_wk, n_good;
static int grp_ok(int m){ /* group m joins v_{m-1} (bit s) and v_m (bit t) */
  unsigned a = s[m] ? F[m-1] : 0, b = t[m] ? F[m] : 0;
  if (!(((a | b) >> m) & 1)) return 0;            /* carrier at m */
#ifndef NOPAIR
  if ((a ^ b) & ~(1u << m)) return 0;             /* pairing at (c, m), c != m */
#endif
  return 1; }
static int p_ok(void){
  unsigned Fx = F[k], Fy = F[0];
  int fx0 = Fx & 1, fxj = (Fx >> j) & 1, fy0 = Fy & 1, fyj = (Fy >> j) & 1;
  int px0 = Px & 1, pxj = (Px >> j) & 1, py0 = Py & 1, pyj = (Py >> j) & 1;
  if (!((fx0 & px0) | (fy0 & py0))) return 0;
  if (!((fxj & pxj) | (fyj & pyj))) return 0;
  if ((fx0 & pxj) != (fy0 & pyj)) return 0;
  if ((fxj & px0) != (fyj & py0)) return 0;
  return 1; }
static void leaf(void){
  nsol++;
  int van = 0, fwd = 0, bwd = 0;
  for (int m = 1; m <= k; m++){
    int v1 = (!s[m] || !F[m-1]), v2 = (!t[m] || !F[m]);
    if (v1) fwd++;   /* vanishing cell at v_{m-1}: g_m takes v_m */
    if (v2) bwd++;
    van += v1 + v2; }
  if (mode == 0){
    if (j > k) viol1++;
    if (!van){ n_novan++; if (k != 1) viol2++; }
    if (fwd && bwd){ n_both++; viol3++; } else if (fwd) n_fwd++; else if (bwd) n_bwd++;
  } else {
    if (j <= k){
      int vw = (wpos == 0) ? (!s[j] || !F[j-1]) : (!t[j] || !F[j]);
      if (vw) { nsol--; return; }               /* w must be non-vanishing */
      if (wpos == 1 && j == k){ n_wk++; return; }
      if (k == 1 && !van && wpos == 0) n_good++; else violD++;
    } else violD++;
  } }
static void rec(int v){ /* assign F[v] */
  unsigned lim, pm = 1u | (1u << j);
  if (v > k){ if (p_ok()) leaf(); return; }
  lim = 1u << d;
  for (unsigned f = 0; f < lim; f++){
    if ((v == 0 || v == k) && (f & ~pm)) continue;
    F[v] = f;
    if (v >= 1 && !grp_ok(v)) continue;
    rec(v + 1); } }
int main(int argc, char **argv){
  mode = argv[1][0] == 'D'; k = atoi(argv[2]); d = atoi(argv[3]); j = atoi(argv[4]);
  unsigned pm = 1u | (1u << j); unsigned sub[4] = {0, 1u, 1u << j, pm};
  for (int wp = 0; wp < ((mode && j <= k) ? 2 : 1); wp++){ wpos = wp;
  for (int pb = 0; pb < (1 << (2 * k)); pb++){
    for (int m = 1; m <= k; m++){ s[m] = (pb >> (2 * (m - 1))) & 1; t[m] = (pb >> (2 * (m - 1) + 1)) & 1; }
    for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++){
      Px = sub[a]; Py = sub[b];
      if (mode && Px != (1u << j)) continue;
      rec(0); } } }
  if (mode == 0) printf("C k=%d d=%d j=%d: solutions %lld; j off cycle (viol 1) %lld; no vanishing cell %lld (k != 1: viol 2 %lld); forced all forward %lld, all backward %lld, both ways (viol 3) %lld\n", k, d, j, nsol, viol1, n_novan, viol2, n_fwd, n_bwd, n_both);
  else printf("D k=%d d=%d j=%d: solutions %lld; w at v_k (not a linear support) %lld; conclusion of Lemma D holds %lld; violations %lld\n", k, d, j, nsol, n_wk, n_good, violD);
  return 0; }
