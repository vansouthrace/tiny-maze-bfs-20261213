from glob import*
p,=glob('/input/*');t=open(p).read().split()[1:];o=''
while t:
 R,C=map(int,t[:2]);W=C+1;g='#'*W+'#'.join(t[2:2+R])+'#'*W;t=t[2+R:];s,e=map(g.find,'SE');v=f={s};d=0
 while f and e not in v:d+=1;f={x+k for x in f for k in(1,-1,W,-W)if g[x+k]!='#'}-v;v|=f
 o+=f'{d if e in v else-1}\n'
open(f'/output/{p[7:-3]}.out','w').write(o)
