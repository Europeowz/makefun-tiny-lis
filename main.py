from bisect import*
from glob import*
f,=glob('/input/*');N=next;a=map(int,open(f).read().split());w=open(f.replace('in','out'),'w').write
for _ in[0]*N(a):
 t=[]
 for x in map(N,[a]*N(a)):t[(i:=bisect_left(t,x)):i+1]=[x]
 w(f'{len(t)}\n')