#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <cstdint>
#include <cassert>
#include <algorithm>
using namespace std;using U=__uint128_t;using ull=uint64_t;
const int N=512, NN=1<<18;
struct Plane{int a,b;};
vector<Plane> planes(int n){vector<Plane> p;for(int a=1;a<(1<<n);a++)for(int b=a+1;b<(1<<n);b++)if((a^b)>b)p.push_back({a,b});return p;}
int gf_rank(vector<int> v){int B[9]={},r=0;for(int x:v)while(x){int k=31-__builtin_clz(x);if(B[k])x^=B[k];else{B[k]=x;r++;break;}}return r;}
vector<int> coordinates(int n,vector<int> base){for(int i=0;i<n;i++){auto v=base;v.push_back(1<<i);if(gf_rank(v)>(int)base.size())base.push_back(1<<i);}assert((int)base.size()==n);vector<int> rev(1<<n);for(int x=0;x<(1<<n);x++){int y=0;for(int j=0;j<n;j++)if(x>>j&1)y^=base[j];rev[y]=x;}return rev;}
U mask[7];U wedge(U f,int x){U r=0;for(int i=0;i<7;i++)if(x>>i&1)r^=(f&mask[i])<<(1<<i);return r;}
vector<int> mon(U x){vector<int> v;for(int i=0;i<128;i++)if((x>>i)&1)v.push_back(i);return v;}
U project(const vector<int>& T,const vector<int>& images){U r=0;for(int t:T){U f=1;for(int i=0;i<9;i++)if(t>>i&1)f=wedge(f,images[1<<i]);r^=f;}return r;}
int support(U T){vector<int> v;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++){int x=0;for(int k=0;k<7;k++)if(k!=i&&k!=j&&((T>>((1<<i)|(1<<j)|(1<<k)))&1))x^=1<<k;v.push_back(x);}return gf_rank(v);}
int main(){for(int i=0;i<7;i++)for(int j=0;j<128;j++)if(!(j>>i&1))mask[i]|=U(1)<<j;
 auto p9=planes(9),p7=planes(7);assert(p9.size()==43435&&p7.size()==2667);int words=(p9.size()+63)/64;
 vector<int> id9(NN,-1);int id7[128][128];for(auto& row:id7)fill(begin(row),end(row),-1);
 auto reg=[&](auto& p,auto set){for(int i=0;i<(int)p.size();i++){auto [a,b]=p[i];int c=a^b;set(a,b,i);set(b,a,i);set(a,c,i);set(c,a,i);set(b,c,i);set(c,b,i);}};
 reg(p9,[&](int a,int b,int i){id9[a|(b<<9)]=i;});reg(p7,[&](int a,int b,int i){id7[a][b]=i;});
 vector<array<U,128>> trans(p7.size());for(int k=0;k<(int)p7.size();k++){auto [a,b]=p7[k];auto rev=coordinates(7,{a,b});for(int t=0;t<128;t++)if(__builtin_popcount((unsigned)t)==3){U r=1;for(int i=0;i<7;i++)if(t>>i&1)r=wedge(r,rev[1<<i]);trans[k][t]=r;}}
 int pidx[32]={};vector<int> p5;for(int i=0;i<32;i++)if(__builtin_popcount((unsigned)i)==2){pidx[i]=p5.size();p5.push_back(i);}assert(p5.size()==10);
 uint32_t ann[1024]={};for(int q=0;q<1024;q++){U f=0;for(int i=0;i<10;i++)if(q>>i&1)f|=U(1)<<p5[i];for(int m=1;m<32;m++)if(!wedge(f,m))ann[q]|=uint32_t(1)<<m;}
 vector<vector<int>> T(7);for(int a=0;a<3;a++)for(int b=0;b<3;b++)T[a].push_back((1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3)));
 T[3]=T[0];T[3].insert(T[3].end(),T[1].begin(),T[1].end());T[3].insert(T[3].end(),T[2].begin(),T[2].end());int k=4;for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){T[k]=T[a];T[k].insert(T[k].end(),T[b].begin(),T[b].end());k++;}
 vector<vector<unsigned char>> A(7,vector<unsigned char>(NN));vector<vector<int>> xs(7);vector<vector<vector<ull>>> good(7,vector<vector<ull>>(p9.size()));
 for(int s=0;s<7;s++){ifstream f("set"+to_string(s)+".txt");int x;while(f>>x){A[s][x]=1;xs[s].push_back(x);}ull total=0;int done=0;
 for(int x:xs[s]){int idx=id9[x];assert(idx>=0);auto& bs=good[s][idx];if(!bs.empty())continue;bs.resize(words);done++;auto [a,b]=p9[idx];auto rev=coordinates(9,{a,b});for(auto& r:rev)r>>=2;U t=project(T[s],rev);auto mons=mon(t);int d=support(t);assert(d>=3&&d<=6);
 vector<unsigned char> ok(p7.size());for(int j=0;j<(int)p7.size();j++){U q=0;for(int m:mons)q^=trans[j][m];int f=0,g=0;bool bad=false;for(int m:mon(q)){int lo=m&3;if(!lo){bad=true;break;}if(lo==1)f^=1<<pidx[m>>2];if(lo==2)g^=1<<pidx[m>>2];}ok[j]=!bad&&(ann[f]&ann[g]);}
 bool line[128]={};if(d==3)for(int u=1;u<128;u++)line[u]=!wedge(t,u);
 for(int j=0;j<(int)p9.size();j++){auto [c,e]=p9[j];int u=rev[c],v=rev[e];bool yes=false;if(u&&v&&u!=v)yes=ok[id7[u][v]];else yes=line[u|v];if(yes){bs[j/64]|=1ull<<(j%64);total++;}}
 }cout<<"slice "<<s<<" distinct L "<<done<<" compatible (L,M) "<<total<<endl;}
 int w=(xs[2].size()+63)/64;vector<vector<ull>> B(xs[0].size(),vector<ull>(w)),C(xs[1].size(),vector<ull>(w));
 for(int i=0;i<(int)xs[0].size();i++)for(int j=0;j<(int)xs[2].size();j++)if(A[5][xs[0][i]^xs[2][j]])B[i][j/64]|=1ull<<(j%64);
 for(int i=0;i<(int)xs[1].size();i++)for(int j=0;j<(int)xs[2].size();j++)if(A[6][xs[1][i]^xs[2][j]])C[i][j/64]|=1ull<<(j%64);
 ofstream rec("common-records.txt");ull candidates=0,passing=0,total=0;bool found=false;for(int i=0;i<(int)xs[0].size();i++){int x=xs[0][i];auto [a,b]=p9[id9[x]];if(x!=(a|(b<<9)))continue;
 for(int j=0;j<(int)xs[1].size();j++){int y=xs[1][j],s=x^y;if(!A[4][s])continue;
 for(int k=0;k<w;k++){ull v=B[i][k]&C[j][k];while(v){int idx=64*k+__builtin_ctzll(v);v&=v-1;int z=xs[2][idx];if(!A[3][s^z])continue;candidates++;
 int cs[7]={x,y,z,s^z,s,x^z,y^z};const ull* bp[7];for(int g=0;g<7;g++)bp[g]=good[g][id9[cs[g]]].data();ull cnt=0;int first=-1;for(int l=0;l<words;l++){ull q=bp[0][l]&bp[1][l]&bp[2][l]&bp[3][l]&bp[4][l]&bp[5][l]&bp[6][l];if(q&&first<0)first=64*l+__builtin_ctzll(q);cnt+=__builtin_popcountll(q);while(q){int id=64*l+__builtin_ctzll(q);q&=q-1;rec<<x<<" "<<y<<" "<<z<<" "<<p9[id].a<<" "<<p9[id].b<<"\n";}}if(cnt){passing++;total+=cnt;if(!found){found=true;cout<<"first common M "<<p9[first].a<<','<<p9[first].b<<" maps ";for(int q:{x,y,z})cout<<(q&511)<<','<<(q>>9)<<' ';cout<<endl;}}
 }}}}cout<<"normalized maps "<<candidates<<" maps with common M "<<passing<<" (map,M) "<<total<<endl;
 return 0;
}
