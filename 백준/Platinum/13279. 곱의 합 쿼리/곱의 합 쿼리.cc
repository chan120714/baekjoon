#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<int,int> pi;
typedef pair<ll,ll> pll;
using ll = long long int;
ll MOD = 998244353;
const ll G = 3;

ll ipow(ll x, ll y) {
    ll res = 1;
    while (y) {
        if (y & 1) res = res * x % MOD;
        x = x * x % MOD;
        y >>= 1;
    }
    return res;
}

void ntt(vector<ll> &a, bool inv){
    int n = a.size();

    // bit reversal
    for (int i = 1, j = 0; i < n; i++){
        int b;
        for (b = n >> 1; j & b; b >>= 1) j ^= b;
        j ^= b;
        if (i < j) swap(a[i], a[j]);
    }
    
    for (int half = 1, i = 2; i <= n; i <<= 1, half <<= 1){
        ll wl = ipow(G, (MOD - 1) / i); //nth Roots of Unity
        if (inv) wl = ipow(wl, MOD - 2); // 역원
        
        for (int j = 0; j < n; j += i){
            ll w = 1;
            for (int k = 0; k < (i >> 1); k++){
                ll u = a[j+k], v = a[j+k+half] * w % MOD;

                a[j+k] = u + v >= MOD ? u + v - MOD : u + v;
                a[j+k+half] = u - v < 0 ? u - v + MOD : u - v;
                // a[j+k] = (u + v) % MOD
                // a[j+k+half] = (u - v + MOD) % MOD

                w = w * wl % MOD;
            }
        }
    }
    // 역변환 
    if (inv) {
        ll ivn = ipow(n, MOD - 2);
        for (int i = 0; i < n; i++) a[i] = a[i] * ivn % MOD;
    }
}

vector<ll> mul(vector<ll> &A, vector<ll> &B){
    vector<ll> a=A,b=B;
    int n = 1;
    int x = a.size() + b.size() - 1;
    while (n < x) n <<= 1; // 2^n꼴로
    a.resize(n); b.resize(n); // 2^n 크기로 변환 

    ntt(a, 0); ntt(b, 0); // 정방향 변환
    for (int i = 0; i < n; i++) a[i] = a[i] * b[i] % MOD; // 곱셈 계산
    ntt(a, 1); // 역변환

    a.resize(x); // 필요한 크기로 변환
    return a;
}
int main(){
    cin.tie(0);cout.tie(0);
    ios::sync_with_stdio(false);
    
    int n,q,k;cin >> n;
    const ll P=998244353,Q=1004535809,mod=100003;
    MOD=Q;
    ll inv=ipow(P,Q-2);
    vector<vector<ll>> a(n);

    for (int i=0;i<n;i++){
        ll x;cin >> x;
        a[i]={1,x};
    }
    while (a.size()>1){
        vector<vector<ll>> b;

        for (int i=0;i+1<a.size();i+=2){
            MOD=P;
            auto x=mul(a[i],a[i+1]);

            MOD=Q;
            auto y=mul(a[i],a[i+1]);

            for (int j=0;j<x.size();j++){
                x[j]=(x[j]+P*((y[j]-x[j]+Q)%Q*inv%Q))%mod;
            }
            b.push_back(x);
        }
        if(a.size()&1) b.push_back(a.back());
        a=b;
    }
    cin >> q;
    while (q--){
        cin >> k;
        cout << a[0][k] << '\n';
    }
    return 0;
}