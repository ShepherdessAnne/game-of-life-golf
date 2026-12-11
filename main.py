import os
n=os.listdir('/input')[0];d=open('/input/'+n).read().split();R,C,T=map(int,d[:3])
z=[0]*C
g=[z]+[[c=='#' for c in r]for r in d[3:]]+[z]
for _ in range(T):
 h=[list(map(sum,zip([0]+r, r, r[1:]+[0]))) for r in g]
 g=[z]+[[1 if h[y][x]+h[y+1][x]+h[y+2][x]==3 or h[y][x]+h[y+1][x]+h[y+2][x]==4 and g[y+1][x] else 0 for x in range(C)]for y in range(R)]+[z]
open('/output/'+n[:-2]+'out','w').write('\n'.join(''.join('#' if c else '.' for c in r) for r in g[1:-1])+'\n')
