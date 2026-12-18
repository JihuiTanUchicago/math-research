/* Audit pass 2, row 23: exhaustive search for Q_G = R R' modulo I with R, R' in the annihilator of Q_G.
   Input (stdin): output of audit_item23_pass2_export.py.  For every R (Gray code over the annihilator) the
   vectors R R_j are eliminated and the target is tested for membership in their span.
   gcc -O2 -o search audit_item23_pass2_search.c ; python3 audit_item23_pass2_export.py C7 | ./search
   Second AI audit; not a proof. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define W 18
#define D 26
typedef unsigned long long u64;
static u64 tab[D][D][W], tgt[W], cur[D][W], bas[D][W]; static int bp[D];
static void parse(const char*s,u64*v){ int n=strlen(s),i; memset(v,0,W*8);
  for(i=0;i<n;i++){ char c=s[n-1-i]; int x=(c>='a')?c-'a'+10:c-'0'; v[i/16]|=(u64)x<<(4*(i%16)); } }
static int top(const u64*v){ int w; for(w=W-1;w>=0;w--) if(v[w]) return w*64+63-__builtin_clzll(v[w]); return -1; }
int main(void){
  char name[64],buf[4096],x1[16],x2[16],x3[16]; int d,nb,al,mr,c3,i,j,w;
  while(scanf("%63s %d %d %15s %d %15s %d %15s %d",name,&d,&nb,x1,&al,x2,&mr,x3,&c3)==9){
    if(d>D||nb>W*64){ fprintf(stderr,"too large\n"); return 1; }
    scanf("%4095s",buf); parse(buf,tgt);
    for(i=0;i<d;i++) for(j=0;j<d;j++){ scanf("%4095s",buf); parse(buf,tab[i][j]); }
    memset(cur,0,sizeof cur);
    unsigned long step,g_prev=0,found=0,first=0;
    for(step=1; step<(1ul<<d); step++){
      unsigned long g=step^(step>>1); int k=__builtin_ctzl(g^g_prev); g_prev=g;
      for(j=0;j<d;j++) for(w=0;w<W;w++) cur[j][w]^=tab[k][j][w];
      int nbas=0; u64 v[W];
      for(j=0;j<=d;j++){ memcpy(v, j<d?cur[j]:tgt, sizeof v);
        int t=top(v), b;
        while(t>=0){ for(b=0;b<nbas;b++) if(bp[b]==t) break;
          if(b==nbas) break; for(w=0;w<W;w++) v[w]^=bas[b][w]; t=top(v); }
        if(j<d){ if(t>=0){ memcpy(bas[nbas],v,sizeof v); bp[nbas++]=t; } }
        else if(t<0){ found++; if(!first) first=g; } }
    }
    printf("%s: alpha=%d mr=%d complement 3-colourable=%d, dim Ann=%d, quartic coordinates=%d: %lu of %lu elements R admit R' with R R' = Q_G mod I%s\n",
      name,al,mr,c3,d,nb,found,(1ul<<d)-1, (found>0)==(c3!=0)? "  [agrees with Claim X and its converse]":"  [*** DISAGREES with 'product iff complement 3-colourable']");
    fflush(stdout);
  }
  return 0;
}
