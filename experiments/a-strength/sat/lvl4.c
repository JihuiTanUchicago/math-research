#include <stdio.h>
#include <stdlib.h>
#define V 7
int ne=0,ea[21],eb[21],star[V],ntri=0,tri[35];
int stc_le3(unsigned g){
    // triangles present
    int tp[35],nt=0; for(int i=0;i<ntri;i++) if((g&tri[i])==tri[i]) tp[nt++]=tri[i];
    for(int S=0;S<(1<<V);S++){ int k=__builtin_popcount(S); if(k>3) continue;
        unsigned c=0; for(int v=0;v<V;v++) if(S>>v&1) c|=star[v];
        unsigned rem=g&~c; if(!rem) return 1; int r=3-k; if(r==0) continue;
        if(__builtin_popcount(rem)>3*r) continue;
        for(int i=0;i<nt;i++){ unsigned r1=rem&~tp[i]; if(!r1) return 1; if(r<2) continue;
            for(int j=i+1;j<nt;j++){ unsigned r2=r1&~tp[j]; if(!r2) return 1; if(r<3) continue;
                for(int l=j+1;l<nt;l++) if(!(r2&~tp[l])) return 1; } }
    }
    return 0;
}
int main(){
    for(int a=0;a<V;a++) for(int b=a+1;b<V;b++){ea[ne]=a;eb[ne]=b;star[a]|=1<<ne;star[b]|=1<<ne;ne++;}
    for(int a=0;a<V;a++) for(int b=a+1;b<V;b++) for(int c=b+1;c<V;c++){ int m=0; for(int e=0;e<ne;e++) if((ea[e]==a||ea[e]==b||ea[e]==c)&&(eb[e]==a||eb[e]==b||eb[e]==c)) m|=1<<e; tri[ntri++]=m; }
    long cnt=0;
    for(unsigned g=1;g<(1u<<ne);g++){
        if(stc_le3(g)) continue;
        int minimal=1; for(int e=0;e<ne&&minimal;e++) if(g>>e&1) if(!stc_le3(g&~(1u<<e))) minimal=0;
        if(minimal){ cnt++; printf("%u\n",g); }
    }
    fprintf(stderr,"labelled minimal graphs with stc>=4 on 7 vertices: %ld\n",cnt); return 0;
}
