import os
from bisect import bisect_left as B
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0];d=list(map(int,open(i+'/'+f,'rb').read().split()));p=1;r=[]
for _ in range(d[0]):
 n=d[p];a=d[p+1:p+1+n];p+=n+1;t=[]
 for x in a:
  j=B(t,x)
  if j==len(t):t+=x,
  else:t[j]=x
 r+=len(t),
os.makedirs(o,exist_ok=1)
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(map(str,r))+'\n')
