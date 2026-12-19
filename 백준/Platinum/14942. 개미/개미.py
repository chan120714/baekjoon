import sys
from bisect import*
sys.setrecursionlimit(10**6)
input=sys.stdin.readline

n=int(input())
e=[0]+[int(input()) for _ in range(n)]
g=[[] for _ in range(n+1)]
for _ in range(n-1):
    a,b,c=map(int,input().split())
    g[a].append((b,c))
    g[b].append((a,c))

p=[]
d=[]
r=[0]*-~n

def dfs(u,v,w):
    p.append(u)
    d.append(w)
    r[u]=p[bisect_left(d,w-e[u])]
    for a,b in g[u]:
        if a!=v:
            dfs(a,u,w+b)
    p.pop()
    d.pop()

dfs(1,0,0)
print(*r[1:],sep='\n')