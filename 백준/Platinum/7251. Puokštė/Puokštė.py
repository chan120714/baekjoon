import sys
input=sys.stdin.readline
from bisect import bisect_left,bisect_right
mod=10**9+7
res=0
n,m=map(int,input().split())
if m==1:
    print(1)
    exit()
a=[[]for i in range(n)]
for i in range(n):
    x=input()
    for j in range(m):
        if x[j]=='X':
            a[i].append(j)
d=[1]*len(a[0])

for i in range(n):
    k=len(a[i])
    res=0

    if i+1<n:
        dif=[0]*(len(a[i+1])+1)
        l=[max(0,bisect_right(a[i+1],a[i][j-1]+1 if j else 0)-1)for j in range(k)]
        r=[min(len(a[i+1])-1,bisect_left(a[i+1],a[i][j+1] if j+1<k else m-1)-1)for j in range(k)]
    for j in range(1,k+1):
        for c,v in enumerate(d):
            if i==n-1:
                res=(res+v)%mod
            else:
                dif[l[c]]+=v
                dif[r[c+j-1]+1]-=v
        d=[(d[j]+d[j+1])%mod for j in range(len(d)-1)]
    if i+1<n:
        d=[]
        v=0
        for i in dif[:-1]:
            v=(v+i)%mod
            d.append(v)
print(res)
