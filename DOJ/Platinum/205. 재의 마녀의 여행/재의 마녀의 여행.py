import sys
from bisect import bisect_right
input=sys.stdin.readline

n,c=map(int,input().split())
*a,=map(int,input().split())
*b,=map(int,input().split())
dp=[-c]

for x,y in zip(a,b):
    k=bisect_right(dp,-(x+y))
    if not k:continue
    if k==len(dp):dp.append(-y)
    else:dp[k]=min(dp[k],-y)
print(len(dp)-1)