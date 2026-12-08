import sys
input=sys.stdin.readline
sys.setrecursionlimit(10**6)

n,k=map(int,input().split())
m=998244353
r=0
for i in map(int,input().split()):r+=i*~-i
print(r*pow(2,-n,m)%m)