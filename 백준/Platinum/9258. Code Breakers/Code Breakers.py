import sys
input=sys.stdin.readline
from math import isqrt

for t in range(int(input())):
    n,e,c=map(int,input().split())
    p,q=0,0
    for i in range(2,isqrt(n)+2):
        if n%i==0:
            p=i
            q=n//i
            break
    mod=(p-1)*(q-1)
    d=pow(e,-1,mod)
    print(f'Data Set {t+1}:')
    print(pow(c,d,n))
    print()
