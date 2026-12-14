import os
n=os.listdir('/input')[0]
f=open('/output/'+n[:-2]+'out','w')
l=open('/input/'+n).read().split()
p=1
for _ in range(int(l[0])):
 r,c=map(int,l[p:p+2]);w=c+1
 g='#'*w+'#'.join(l[p+2:p+r+2])+'#'*w;p+=r+2
 q={g.index('S')};e=g.index('E');s={*q};d=0
 while q and e not in q:
  q={y for x in q for y in(x-1,x+1,x-w,x+w)if g[y]!='#'and y not in s};s|=q;d+=1
 print(d if e in q else-1,file=f)
