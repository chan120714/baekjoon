import sys
input=sys.stdin.readline


def f(a):
    s=set()
    b=[]
    m=0
    for x in a:
        b+=m,
        s.add(x)
        while m in s:m+=1
    return b
for __ in range(int(input())):
    n,q=map(int,input().split())
    *a,=map(int,input().split())
    b=f(a)
    c=f(b)

    for i in range(q):
        k,p=map(int,input().split())
        p-=1

        if k==1:print(b[p])
        elif p<k-2:print(p)
        else:print(c[p-k+2]+k-2)
