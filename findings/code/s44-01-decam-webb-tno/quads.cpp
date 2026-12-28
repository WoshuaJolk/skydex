#include <array>
#include <vector>
#include <algorithm>
#include <cmath>
#include <cstdio>
using namespace std;
using Tri=array<int,3>;using Four=array<int,4>;using Out=array<int,6>;
struct Entry{int a,b,other,k;};
struct Pair {Four i;int k,l;};
extern "C" int combine(int n,Tri*t,double*z,int*ep,double*date,Out*out,int cap){
    vector<Entry> e;e.reserve(3*n);
    for(int i=0;i<n;i++){
        auto a=t[i];
        e.push_back({a[0],a[1],a[2],i});e.push_back({a[0],a[2],a[1],i});e.push_back({a[1],a[2],a[0],i});
    }
    sort(e.begin(),e.end(),[](Entry a,Entry b){if(a.a!=b.a)return a.a<b.a;if(a.b!=b.b)return a.b<b.b;return a.other<b.other;});
    vector<Pair> pairs;
    for(int i=0,j=0;i<e.size();i=j){
        for(j=i+1;j<e.size()&&e[j].a==e[i].a&&e[j].b==e[i].b;j++);
        if(j==i+1||ep[e[i].other]==ep[e[j-1].other])continue;
        for(int p=i;p<j;p++)for(int q=p+1;q<j;q++){
            Entry a=e[p],b=e[q];
            if(ep[a.other]==ep[b.other]||max(z[a.k]/z[b.k],z[b.k]/z[a.k])>1.45)continue;
            Four f={a.a,a.b,a.other,b.other};sort(f.begin(),f.end());
            if(date[f[3]]-date[f[0]]<=12.)continue;
            pairs.push_back({f,min(a.k,b.k),max(a.k,b.k)});
            if(pairs.size()>8000000)return -1;
        }
    }
    sort(pairs.begin(),pairs.end(),[](Pair a,Pair b){return a.i<b.i;});
    int r=0;
    for(int i=0,j=0;i<pairs.size();i=j){
        Four f=pairs[i].i;int h[4]={-1,-1,-1,-1},nh=0;int best=-1;double span=0;
        for(j=i;j<pairs.size()&&pairs[j].i==f;j++){
            for(int k:{pairs[j].k,pairs[j].l}){
                if(find(h,h+nh,k)==h+nh&&nh<4)h[nh++]=k;
                double b=date[t[k][2]]-date[t[k][0]];
                if(b>span||(b==span&&k<best)){best=k;span=b;}
            }
        }
        if(r>=cap)return -2;
        out[r++]={f[0],f[1],f[2],f[3],best,nh};
    }
    return r;
}
