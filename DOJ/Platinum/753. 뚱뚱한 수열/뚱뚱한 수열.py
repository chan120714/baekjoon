import sys
input=sys.stdin.readline
from heapq import*
from bisect import bisect_left


for __ in range(int(input())):
    n=int(input())
    *a,=map(int,input().split())
    a=[-i for i in a[::-1]]

    dp=[]
    lis=[]

    for i in a:
        k=bisect_left(lis,i)
        if k==len(lis):lis.append(i)
        else:lis[k]=i

        dp.append(k+1)
    k=len(lis)
    res=[]

    for i in range(n-1,-1,-1):
        if dp[i]==k:
            res.append(-a[i])
            k-=1
            if k==0:
                break
    print(*res)
    print(sum(res))
