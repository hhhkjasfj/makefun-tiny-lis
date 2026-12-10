import glob,bisect
f,=glob.glob('/input/*')
a=map(int,open(f).read().split());r='';N=next
for _ in' '*N(a):
 d=[]
 for _ in' '*N(a):j=bisect.bisect_left(d,x:=N(a));d[j:j+1]=x,
 r+=f'{len(d)}\n'
open('/output/'+f[7:-2]+'out','w').write(r)
