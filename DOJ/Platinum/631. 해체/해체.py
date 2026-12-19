import sys
input=sys.stdin.readline
sys.setrecursionlimit(10**6)
for __ in range(int(input())):
    n,m=map(int,input().split())
    parent=[i for i in range(n+1)]
    def find(x):
        if x==parent[x]:return x
        parent[x]=find(parent[x])
        return parent[x]

    def union(x,y):
        x=find(x)
        y=find(y)
        if x!=y:
            parent[y]=x

    w=[0]+list(map(int,input().split()))
    res=0
    g=[]
    for i in range(m):
        u,v=map(int,input().split())
        res+=min(w[u],w[v])
        g.append((abs(w[u]-w[v]),u,v,i+1))

    g.sort()

    v1=[]
    v2=[]
    for v,x,y,i in g:
        x=find(x)
        y=find(y)
        if x==y:
            v1.append(i)
            continue
        res+=v
        v2.append(i)
        union(x,y)
    print(res)
    print(*(v1+v2))
