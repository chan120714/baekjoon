import sys
input=sys.stdin.readline

mod=10**9+7
f=[1]
for i in range(200000):f+=f[-1]*-~i%mod,

def comb(n,k):
    if k<0 or k>n:return 0
    return f[n]*pow(f[k]*f[n-k],-1,mod)%mod

for __ in range(int(input())):
    n,k=map(int,input().split())
    a=sorted(map(int,input().split()))
    m=a[n//2]
    l=sum(x<m for x in a)
    r=sum(x>m for x in a)
    s=n-k
    h=s//2+1
    t=comb(n,s)
    res=t
    for x in (l,r):
        for i in range(h,min(x,s)+1):res=(res-comb(x,i)*comb(n-x,s-i))%mod
    print(res*pow(t,-1,mod)%mod)
