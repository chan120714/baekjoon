from math import*
for s in[*open(0)][2::2]:d=prod(map(perm,map(int,a:=s.split())));print(perm(len(a)*(d>1))//d%(10**9+7))