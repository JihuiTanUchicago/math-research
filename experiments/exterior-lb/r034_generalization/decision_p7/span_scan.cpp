// Enumerate selected coordinate edges and all invertible permitted pairings
// containing the marked matching. Validate double-row residuals at nonedges.
#include <array>
#include <bit>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using std::array;
using std::vector;
using Matrix = array<int,7>;

int inverse(Matrix rows, Matrix& inv) {
    for (int i=0;i<7;i++) inv[i]=1<<i;
    for (int i=0;i<7;i++) {
        int j=i;
        while (j<7 && !(rows[j]>>i&1)) j++;
        if (j==7) return 0;
        std::swap(rows[j],rows[i]);
        std::swap(inv[j],inv[i]);
        for (j=0;j<7;j++) if (j!=i && (rows[j]>>i&1)) {
            rows[j]^=rows[i];
            inv[j]^=inv[i];
        }
    }
    return 1;
}

struct Fiber {
    array<int,14> edge{}, target{};
    array<int,21> unknown{}, one0{}, one1{};
    vector<std::pair<int,int>> residual;

    void prepare() {
        for (int i=0;i<14;i++) for (int v=0;v<21;v++) {
            int q=edge[i]|(1<<v);
            bool unique=std::popcount(unsigned(q))==3;
            for (int j=0;j<14 && unique;j++)
                if (i!=j && (q&edge[j])==edge[j]) unique=false;
            if (!unique) unknown[v]|=1<<i;
            else for (int j=0;j<14;j++) if (q==target[j])
                (j<7 ? one0[v] : one1[v])|=1<<i;
        }
        for (int a=0;a<21;a++) for (int b=0;b<a;b++) {
            int pair=(1<<a)|(1<<b);
            bool selected=false;
            for (int e:edge) selected|=pair==e;
            if (!selected) residual.emplace_back(a,b);
        }
    }

    int obstruction(const Matrix& inv) const {
        // K = H^{-1} = [0 inv^T; inv 0]. Apply K to a column.
        Matrix transpose{};
        for (int i=0;i<7;i++) for (int j=0;j<7;j++)
            transpose[i]|=((inv[j]>>i)&1)<<j;
        array<int,21> maybe{}, forced{};
        for (int a=0;a<21;a++) {
            for (int i=0;i<14;i++) {
                int neighbors=i<7 ? (transpose[i]<<7) : inv[i-7];
                if (unknown[a]>>i&1) maybe[a]|=neighbors;
                if (one0[a]>>i&1) forced[a]^=neighbors;
            }
        }
        for (auto [a,b]:residual) {
            if ((maybe[a] & (unknown[b]|one1[b])) ||
                (maybe[b] & (unknown[a]|one1[a])) ||
                (forced[a]&unknown[b]) || (forced[b]&unknown[a])) continue;
            if (std::popcount(unsigned((forced[a]&one1[b])^(forced[b]&one1[a])))%2)
                return a*(a-1)/2+b;
        }
        return 254;
    }
};

int main(int argc,char** argv) {
    if (argc!=5) throw std::invalid_argument("lambda marked-offset survivor-file certificate-file");
    int lam=std::stoi(argv[1]), offset=std::stoi(argv[2]);
    std::ofstream out(argv[3]);
    std::ofstream certificate(argv[4], std::ios::binary);
    if (!out || !certificate) throw std::runtime_error("cannot open output");
    array<int,14> target{};
    array<array<int,2>,14> choices{};
    for (int j=0;j<14;j++) {
        int r=j/7,b=(j%7+r*offset)%7;
        target[j]=(1<<b)|(1<<(7+(r+b)%7))|(1<<(14+(r+lam*b)%7));
    }
    for (int j=0;j<14;j++) {
        int center=target[j]&target[(j+7)%14];
        if (std::popcount(unsigned(center))!=1) throw std::runtime_error("bad matching");
        int rest=target[j]^center, bit=rest&-rest;
        choices[j]={center|bit,center|(rest^bit)};
    }
    long long tried=0, singular=0, rejected=0, survived=0;
    for (int word=0;word<(1<<14);word++) {
        Fiber fiber;
        fiber.target=target;
        for (int j=0;j<14;j++) fiber.edge[j]=choices[j][word>>j&1];
        fiber.prepare();
        vector<std::pair<int,int>> extra;
        for (int i=0;i<7;i++) for (int j=0;j<7;j++)
            if (i!=j && (fiber.edge[i]&fiber.edge[7+j])) extra.emplace_back(i,j);
        for (int sel=0;sel<(1<<extra.size());sel++) {
            Matrix m{}, inv{};
            for (int i=0;i<7;i++) m[i]=1<<i;
            for (size_t k=0;k<extra.size();k++) if (sel>>k&1)
                m[extra[k].first]|=1<<extra[k].second;
            tried++;
            int code = inverse(m,inv) ? fiber.obstruction(inv) : 255;
            certificate.put(static_cast<char>(code));
            if (code==255) singular++;
            else if (code!=254) rejected++;
            else {
                survived++;
                out<<word;
                for (int row:m) out<<" "<<row;
                out<<"\n";
            }
        }
    }
    std::cout<<"lambda "<<lam<<" offset "<<offset<<" words 16384 matrices "<<tried
             <<" singular "<<singular<<" forced contradiction "<<rejected
             <<" surviving "<<survived<<"\n";
}
