#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int MAX=2097153;
const ll INF=LLONG_MAX;
typedef pair<ll,ll> pll;
typedef pair<int,int> pi;


struct line{
    ll a,b;
    int i;
    bool operator !=(const line & x){
        return a!=x.a || b!=x.b || i!=x.i;
    }
};

struct Kinetic{
    ll n;
    vector<line> tree;
    vector<ll> melt,T,lazy;
    Kinetic(ll _n) : n(_n), T(4*_n+1), tree(4*_n+1, {0, INF, -1}), melt(4*_n+1, INF), lazy(4*_n+1) {}
    ll f(const line& a,ll x){
        return a.a*x+a.b;
    }
    bool cmp(const line& line1,const line& line2){
        if (line1.i<0) return false;
        if (line2.i<0) return true;
        if (line1.b!=line2.b) return line1.b<line2.b;
        return line1.a<line2.a;
    }
    
    ll next(const line& line1,const line& line2){
    	if (line1.i<0 || line2.i<0) return INF;
        if (line1.a>line2.a){
            ll d=line2.b-line1.b;
            ll ds=line1.a-line2.a;
            return (d+ds-1)/ds;
        }
        return LLONG_MAX;
    }
    void push(ll n,ll st,ll ed){
    	if (st==ed || (!T[n] && !lazy[n])) return;
    	ll m=(st+ed)/2;
    	heaten(n*2+1,st,m,T[n],lazy[n]);
    	heaten(n*2+2,m+1,ed,T[n],lazy[n]);
    	T[n]=0;
		lazy[n]=0;
	}
    void update1(ll n,ll st,ll ed){
        if (st==ed) return;        

        auto line1=tree[2*n+1],line2=tree[2*n+2];
        if (!cmp(line1,line2)){
            swap(line1,line2);
        }
        tree[n]=line1;
        
        melt[n]=min(melt[2*n+1],melt[2*n+2]);
        if (line1!=line2){
            melt[n]=min(melt[n],next(line1,line2));
        }
    }
    void update(ll n,ll st,ll ed,int i,ll a,ll b){
        if (i<st || i>ed) return;
        if (st==ed){
        	if (b==LLONG_MAX) tree[n]={0,LLONG_MAX,-1};
        	else tree[n]={a,b,i};
        	melt[n]=LLONG_MAX;
        	T[n]=0;
			lazy[n]=0;
        	return;
        }
        push(n,st,ed);
        ll m=(st+ed)/2;
        if (i<=m){
        	update(n*2+1,st,m,i,a,b);
            if(b==LLONG_MAX) heaten(n*2+2,m+1,ed,1,0);
        }
		else{
			update(n*2+2,m+1,ed,i,a,b);
            if(b==LLONG_MAX) heaten(n*2+1,st,m,0,a);
        }
		update1(n,st,ed);
    }
    void update(int i,ll a,ll b){
        update(0,0,n-1,i,a,b);
    }

    ll query(ll n,ll st,ll ed,ll l,ll r){
        if (ed<l || st>r)  return LLONG_MAX;
        if (l<=st && ed<=r) return tree[n].b;
        push(n,st,ed);
        ll m=(st+ed)/2;
        return min(query(n*2+1,st,m,l,r),query(2*n+2,m+1,ed,l,r));
    }
    ll query(int s,int e){
        return query(0,0,n-1,s,e);
    }
    void heaten(ll n,ll st,ll ed,ll temp,ll v){
    	if (tree[n].i<0) return;
    	
    	if (melt[n]>temp){
    		tree[n].b=f(tree[n],temp)+v;
    		if (melt[n]!=INF) melt[n]-=temp;
    		T[n]+=temp;
    		lazy[n]+=v;
    		return;
		}
		
		push(n,st,ed);
		
		ll m=(st+ed)/2;
		heaten(n*2+1,st,m,temp,v);
		heaten(n*2+2,m+1,ed,temp,v);
        update1(n,st,ed);
        
    }
};

int main(){
	cin.tie(0);cout.tie(0);
	ios::sync_with_stdio(false);
	
	int n;cin >> n;
	vector<pll> a(n);
	ll s=0,d=0;
	
	for (int i=0;i<n;i++){
		cin >> a[i].first >> a[i].second;
		d+=a[i].first;
	}
	sort(a.begin(),a.end());
	Kinetic Tree(n);
	for (int i=0;i<n;i++){
		d-=a[i].first;
		s+=a[i].second+i*a[i].first;
		Tree.update(i,-a[i].first,a[i].second+i*a[i].first+d);
	}
	vector<ll> res(n);
	for (int i=n-1;i>=0;i--){
		res[i]=s;
		line x=Tree.tree[0];
		s-=Tree.query(0,n-1);
		Tree.update(x.i,x.a,INF);
	}
	for (auto i:res) cout << i << '\n';
}