#include <array>
#include <vector>
#include <cstdint>
#include <iostream>
#include <map>
#include <fstream>
#include <cassert>
using namespace std;
using u=uint64_t; using v128=__uint128_t;
struct Basis { array<u,36> b{}; int r=0; void add(u x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}} };
struct Data{array<u,12> constraints{};array<u,3> diag{}; array<int,3> choice{}; array<int,3> L{};};
vector<Data> make(int a){vector<Data> out;int tr[3][3];for(int b=0;b<3;b++){tr[b][0]=b;tr[b][1]=3+(a+b)%3;tr[b][2]=6+(a+2*b)%3;}
for(int m0=1;m0<8;m0++)for(int m1=1;m1<8;m1++)for(int m2=1;m2<8;m2++){
Data d;d.choice={m0,m1,m2};int im[9]={};for(int j=0;j<3;j++){int m=d.choice[j];for(int i=0;i<3;i++)if((m>>i)&1)d.L[j]|=1<<tr[j][i];int pivot=__builtin_ctz(m),k=0;for(int i=0;i<3;i++)if(i!=pivot){im[tr[j][i]]=1<<(2*j+k);if((m>>i)&1)im[tr[j][pivot]]^=1<<(2*j+k);k++;}}
u rows[6][6]={};int k=0;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++,k++)for(int x=0;x<6;x++)for(int y=x+1;y<6;y++)if((((im[i]>>x)&(im[j]>>y))^((im[i]>>y)&(im[j]>>x)))&1)rows[x][y]^=u(1)<<k;
int z=0;for(int x=0;x<6;x++)for(int y=x+1;y<6;y++)if(x/2==y/2)d.diag[x/2]=rows[x][y];else d.constraints[z++]=rows[x][y];out.push_back(d);
}return out;}
bool onto(Basis b,const Data& d){int r=b.r;for(u x:d.diag)b.add(x);return b.r==r+3;}

int tri[512]; int pa[36]; v128 target[3];
int proj(u x,const Data& d){int v=0;for(int i=0;i<3;i++)v|=(__builtin_parityll(x&d.diag[i])<<i);return v;}
v128 wedge(int l,u q){v128 r=0;while(q){int i=__builtin_ctzll(q);q&=q-1;int z=l&~pa[i];while(z){int j=__builtin_ctz(z);z&=z-1;r^=v128(1)<<tri[pa[i]|(1<<j)];}}return r;}
vector<u> nulls(const Basis& b){vector<u> vs{0};for(int j=0;j<36;j++)if(!b.b[j]){u x=u(1)<<j;for(int i=j+1;i<36;i++)if(b.b[i]&&__builtin_parityll(x&b.b[i]))x^=u(1)<<i;int n=vs.size();for(int i=0;i<n;i++)vs.push_back(vs[i]^x);}return vs;}
bool test(u a,u b,u c,const Data& d,int id){array<u,8> xx{0,a,b,a^b,c,a^c,b^c,a^b^c};array<u,8> rev{};int seen=0;for(int i=0;i<8;i++){int v=proj(xx[i],d);if(seen>>v&1)return false;seen|=1<<v;rev[v]=xx[i];}return (wedge(d.L[0],rev[1])^wedge(d.L[1],rev[2])^wedge(d.L[2],rev[4]))==target[id];}
ofstream records("slice0_candidates.txt"); long long candidates=0, checked0=0, checked1=0;bool solve_case(const Basis& bas,const Data& a,const Data& b,const Data& c){auto vs=nulls(bas);array<vector<pair<u,v128>>,3> choices;for(u x:vs){int v=proj(x,a);for(int i=0;i<3;i++)if(v==(1<<i))choices[i].push_back({x,wedge(a.L[i],x)});}
for(auto [x,wx]:choices[0])for(auto [y,wy]:choices[1])for(auto [z,wz]:choices[2]){candidates++;if((wx^wy^wz)!=target[0])continue;checked0++;records<<x<<" "<<y<<" "<<z;for(auto d:{a,b,c})for(int l:d.L)records<<" "<<l;records<<"\n";if(!test(x,y,z,b,1))continue;checked1++;if(!test(x,y,z,c,2))continue;cout<<"FOUND B "<<x<<' '<<y<<' '<<z<<'\n';for(auto d:{a,b,c}){for(int i:d.L)cout<<i<<',';cout<<' ';}cout<<'\n';return true;}return false;}
int main(){int k=0;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)pa[k++]=(1<<i)|(1<<j);k=0;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)for(int l=j+1;l<9;l++)tri[(1<<i)|(1<<j)|(1<<l)]=k++;for(int a=0;a<3;a++)for(int b=0;b<3;b++)target[a]^=v128(1)<<tri[(1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3))];auto A=make(0),B=make(1),C=make(2);long long pairs=0,triples=0,tested=0;map<int,long long> hist;for(auto& a:A){Basis aa;for(u x:a.constraints)aa.add(x);for(auto& b:B){Basis ab=aa;for(u x:b.constraints)ab.add(x);if(!onto(ab,a)||!onto(ab,b))continue;pairs++;for(auto& c:C){tested++;Basis abc=ab;for(u x:c.constraints)abc.add(x);if(!onto(abc,a)||!onto(abc,b)||!onto(abc,c))continue;triples++;hist[36-abc.r]++;if(solve_case(abc,a,b,c))return 0;}}}cout<<"pairs passing "<<pairs<<" / "<<343*343<<" triple tests "<<tested<<" triple survivors "<<triples<<'\n';for(auto [d,n]:hist)cout<<"dim "<<d<<" count "<<n<<'\n';cout<<"candidate ordered bases "<<candidates<<" exact T0 "<<checked0<<" exact T0 T1 "<<checked1<<" exact all 0\n";}
