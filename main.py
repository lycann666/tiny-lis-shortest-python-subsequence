from bisect import*
import os
f=os.listdir('/input')[0]
w=open('/output/'+f[:-2]+'out','w')
s=map(int,open('/input/'+f).read().split())
for _ in[0]*next(s):
 l=[]
 for x in[next(s)for _ in[0]*next(s)]:l[(j:=bisect_left(l,x)):j+1]=x,
 print(len(l),file=w)
