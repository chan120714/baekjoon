import sys
from functools import cache
input=sys.stdin.readline

for __ in range(int(input())):
    n=int(input())
    D=[[list(map(int,input().split())) for _ in range(n)] for _ in range(n)]

    f=(1<<n)-1
    INF=10**9

    bits=[[(1<<i,i) for i in range(n) if m>>i&1]for m in range(1<<n)]

    @cache
    def dp(i,m,use):
        if not m:
            k=use.bit_length()-1
            d=D[k][i][0]
            return (d,d) if d else (INF,0)
        mn,mx=INF,0

        for bj,j in bits[m]:
            for bk,k in bits[use]:
                d=D[k][i][j]
                if not d: continue

                a,b=dp(j,m^bj,use^bk)

                if not b: continue

                mn=min(mn,a+d)
                mx=max(mx,b+d)

        return mn,mx

    mn,mx=dp(0,f^1,f)
    if mx:print(mn,mx)
    else:print(0,0)