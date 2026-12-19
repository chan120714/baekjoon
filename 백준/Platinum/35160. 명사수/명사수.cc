#include<bits/stdc++.h>
using namespace std;
typedef long long ll;

const int MAX = 1234567;
ll tree[MAX*4],lazy[MAX*4];

void lzy(int n,int s,int e){
    if (!lazy[n]) return;
    tree[n]+=lazy[n];
    if (s!=e){
        lazy[n*2]+=lazy[n];
        lazy[n*2+1]+=lazy[n];
    }
    lazy[n]=0;
    return;
}
void update(int n,int s,int e,int l,int r,ll x){
    lzy(n,s,e);
    if (r<s || e<l) return;
    if (l<=s && e<=r){
        lazy[n]+=x;
        lzy(n,s,e);
        return;
    }
    update(n*2,s,(s+e)/2,l,r,x);
    update(n*2+1,(s+e)/2+1,e,l,r,x);
    tree[n]=max(tree[n*2],tree[n*2+1]);
    return;
}

ll query(int n,int s,int e,int l,int r){
    lzy(n,s,e);
    if (r<s || e<l) return LLONG_MIN;
    if (l<=s && e<=r) return tree[n];
    return max(query(n*2,s,(s+e)/2,l,r),query(n*2+1,(s+e)/2+1,e,l,r));
}

int main(){
	cin.tie(0);cout.tie(0);
	ios::sync_with_stdio(false);
	
	int n,q,c;cin >> n >> q >> c;
	
	for (int i=1;i<=n;i++){
		ll x;cin >> x;
		update(1,1,n,i,i,x+max(c-i,0));
	}
	
	ll res=0,v=0;
	
	int k=min(c-1,n-1);
	
	for (int i=0;i<min(n,q);i++){
		res+=tree[1];
		
		if (i+1==q%n) v=res;
		
		int x=i+1;
		update(1,1,n,x,x,-k);
		
		if (x+k<=n){
			if (k)update(1,1,n,x+1,x+k,1);
		}else{
			update(1,1,n,x+1,n,1);update(1,1,n,1,x+k-n,1);
		}
	}
	
	cout<<(q<n?res:res*(q/n)+v);
}