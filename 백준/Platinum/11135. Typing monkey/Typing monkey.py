import sys
from decimal import *
input=sys.stdin.readline
getcontext().prec=50
def gauss(a):
    n=len(a)

    for i in range(n):
        pivot=i

        for j in range(i+1,n):
            if abs(a[j][i])>abs(a[pivot][i]):
                pivot=j
        if a[pivot][i]==0:
            continue

        a[pivot],a[i]=a[i],a[pivot]

        for j in range(i+1,n):
            if not a[j][i]:continue
            t=a[j][i]/a[i][i]
            for k in range(i,-~n):
                a[j][k]-=a[i][k]*t

    res=[Decimal(0) for i in range(n)]

    for i in range(n-1,-1,-1):
        if a[i][i]==0:
            continue
        p=Decimal(0)
        for j in range(i+1,n):
            p+=res[j]*a[i][j]
        res[i]=(a[i][n]-p)/a[i][i]

    return res

for _ in range(int(input())):
    *v,=map(Decimal,input().split())
    p,q=input().split()

    if p in q:
        print(1)
        continue
    if q in p:
        print(0)
        continue

    s={""}
    for x in (p,q):
        for i in range(1,-~len(x)):s.add(x[:i])

    s=sorted(s,key=len)
    d={x:i for i,x in enumerate(s)}
    n=len(s)
    a=[[Decimal(0)]*-~n for i in range(n)]

    for i,x in enumerate(s):
        a[i][i]=Decimal(1)

        if x==p:
            a[i][n]=Decimal(1)
            continue
        if x==q:
            continue

        for j in range(26):
            if not v[j]:continue
            t=x+chr(j+97)

            if t[-len(p):]==p:t=p
            elif t[-len(q):]==q:t=q
            else:
                while t not in d:t=t[1:]

            a[i][d[t]]-=v[j]

    print(gauss(a)[0])