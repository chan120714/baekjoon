import sys
input=sys.stdin.readline
from collections import deque

n,m=map(int,input().split())
*h,=map(int,input().split())
mod=10**9+7
if h[0]:
    print(0)
    exit()

q=deque()
q.append((0,1))
s=1

for i in range(1,n):
    if h[i]==0:
        q.append((i,s))
        s=s*2%mod
    while q and q[0][0]<=i-m:
        s-=q.popleft()[1]
        s%=mod

    while q and q[-1][0]>i-h[i]:
        s-=q.pop()[1]
        s%=mod
print(s)
