from math import*
f=perm
for s in[*open(0)][2::2]:
 a=[*map(int,s.split())];d=prod(map(f,a));print((d<2or f(len(a))//d)%(10**9+7))