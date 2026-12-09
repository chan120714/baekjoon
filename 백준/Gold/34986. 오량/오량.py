from math import*
f=factorial
for s in[*open(0)][2::2]:
 a=[*map(int,s.split())];d=prod(map(f,a));print((d<2 or f(len(a))//d)%(10**9+7))