from glob import*
f,=glob('/input/*')
t=open(f).read().split()[1:];a=''
while t:
 r,w=int(t[0]),int(t[1])+1
 g='#'*w+'#'.join(t[2:2+r])+'#'*w;t=t[r+2:]
 s,e=map(g.find,'SE');D={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if y not in D and g[y]!='#':D[y]=D[x]+1;q+=y,
 a+=f"{D.get(e,-1)}\n"
open('/output'+f[6:-2]+'out','w').write(a)