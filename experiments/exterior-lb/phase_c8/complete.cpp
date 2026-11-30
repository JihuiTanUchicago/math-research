#define main old_main
#include "common.cpp"
#undef main
struct Lin {array<U,128> b{};void add(U x){for(int i=127;i>=0;i--)if((x>>i)&1){if(b[i])x^=b[i];else{b[i]=x;return;}}} U red(U x)const{for(int i=127;i>=0;i--)if(b[i]&&((x>>i)&1))x^=b[i];return x;}};
int main(){for(int i=0;i<7;i++)for(int j=0;j<128;j++)if(!(j>>i&1))mask[i]|=U(1)<<j;
 vector<vector<int>> T(7);for(int a=0;a<3;a++)for(int b=0;b<3;b++)T[a].push_back((1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3)));
 T[3]=T[0];T[3].insert(T[3].end(),T[1].begin(),T[1].end());T[3].insert(T[3].end(),T[2].begin(),T[2].end());int k=4;for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){T[k]=T[a];T[k].insert(T[k].end(),T[b].begin(),T[b].end());k++;}
 ifstream rec("common-records.txt");ofstream out("G-records.txt"),mid("G-first3.txt");int x,y,z,u,v;ull cases=0;array<ull,8> counts{};while(rec>>x>>y>>z>>u>>v){cases++;auto revM=coordinates(9,{u,v});vector<int> bm(9);for(int i=1;i<512;i++)if(__builtin_popcount((unsigned)revM[i])==1)bm[__builtin_ctz((unsigned)revM[i])]=i;
 int cs[7]={x,y,z,x^y^z,x^y,x^z,y^z};array<U,7> target{};array<array<array<U,7>,14>,7> columns{};
 for(int a=0;a<7;a++){auto rev=coordinates(9,{cs[a]&511,cs[a]>>9});for(auto& q:rev)q>>=2;U F=wedge(wedge(1,rev[u]),rev[v]);Lin b;for(int j=0;j<7;j++)b.add(wedge(F,1<<j));target[a]=b.red(project(T[a],rev));for(int i=0;i<14;i++){U G=wedge(wedge(1,rev[bm[i/7]]),rev[bm[2+i%7]]);for(int j=0;j<7;j++)columns[a][i][j]=b.red(wedge(G,1<<j));}}
 for(int g=1;g<(1<<14);g++){counts[0]++;bool pass=true;for(int a=0;a<7;a++){Lin b;for(int j=0;j<7;j++){U col=0;for(int i=0;i<14;i++)if(g>>i&1)col^=columns[a][i][j];b.add(col);}if(b.red(target[a])){pass=false;break;}counts[a+1]++;if(a==2)mid<<x<<' '<<y<<' '<<z<<' '<<u<<' '<<v<<' '<<g<<'\n';}if(pass)out<<x<<' '<<y<<' '<<z<<' '<<u<<' '<<v<<' '<<g<<'\n';}
 }cout<<"cases "<<cases<<" G counts (before and after each of seven slice tests)";for(auto n:counts)cout<<' '<<n;cout<<endl;
}
