import sys
input=sys.stdin.readline
from math import gcd
n,x=map(int,input().split())
*c,=map(int,input().split())

p,q=0,1

for i in range(n-1):
    s=c[i]
    for j in range(i+1,n):
        s+=c[j]
        if (j-i)*q>p*s:
            p,q=j-i,s
g=gcd(p*x,q)
print(p*x//g,q//g)
