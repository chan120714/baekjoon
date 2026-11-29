dp=[1,1]
M=10**9+7
v=-~M//2
c=[1]
for i in range(1,5120):c=[1]+[(a+b)%M for a,b in zip(c,c[1:])]+[1];dp+=sum(c[j]*dp[j]*dp[i-j]for j in range(i+1))*v%M,
print(dp[int(input())])