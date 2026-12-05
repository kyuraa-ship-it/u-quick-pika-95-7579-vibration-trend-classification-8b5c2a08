B=range;C=len;D=max;E=sorted;F=min;G=list;H=zip;I=sum;J=abs;K=set;L=None;from bisect import bisect_left as bl,bisect_right as br,insort;from math import exp,log,sqrt;from operator import mul;import json;import os
def bo(c,q):
 s=E(c);n=C(s)
 if n==1:return s[0];
 b=q*(n-1);a=int(b);return s[-1]if a+1>=n else s[a]*(1-(b-a))+s[a+1]*(b-a)
def g(c,d):
 e=E(H(c,d));a=I(d)
 if a<=0:return bo(c,.5);
 b=0
 for y,w in e:
  b+=w
  if b>=.5*a:return y;
 return e[-1][0]
def v(d,k):
 n=C(d)
 if n<4:return 0;
 def i(v):
  return[I((x<a for x in v))+(I((x==a for x in v))+1)/2 for a in v]
 e,g=(i(d),i(k));c=(n+1)/2;j=I(((a-c)*(b-c)for a,b in H(e,g)));h=sqrt(I(((a-c)**2 for a in e))*I(((b-c)**2 for b in g)));return j/h if h>0 else 0
def h(t,y,c,o,p):
 n=C(t)
 if C(c)<=2:return True;
 r=K(c);d=[t[i]for i in c];e=[y[i]for i in c];g=[t[i]for i in o];l=E(e);s=D((l[i+1]-l[i]for i in B(C(l)-1)),default=0);u=v(d,e);h,f,k,j=(F(d),D(d),F(g),D(g));m=h<j and f>k and any((k<x<j for x in d))and any((h<x<f for x in g))
 if u>=.8 and s<.55 and(not m):return False;
 if D(e)-F(e)<.4 and C(c)>=6 and(f-h>=10)and(j-k>=14)and(C(o)>=7)and(p<1.9)and(not m):return False;
 b=[];a=0
 for i in B(n):
  if i in r:a+=1;
  elif a:b+=[a];a=0;
 if a:b+=[a];
 q=bo(b,.5)if b else 0;return C(b)<=8 or p>=2.2 or q>=2.5
def er(t,y):
 n=C(t)
 if n<4:return[True]*n;
 b=E(B(n),key=lambda i:y[i]);a=[y[i]for i in b];c=[(a[s+1]-a[s],s)for s in B(n-1)if a[s+1]-a[s]>=.7 and n-s-1>=5];c.sort(reverse=True)
 for g,s in c[:3]:
  d=b[:s+1];f=b[s+1:]
  if h(t,y,d,f,g):
   e=K(d);return[i not in e for i in B(n)]
 return[True]*n
def dr(t,y):
 n=C(t);g=[False]*n
 for i in B(n):
  j=i-3 if i>=3 else 0;h=i+4 if i+4<=n else n
  if j==i or h==i+1:continue;
  c=E(y[j:i]);e=E(y[i+1:h]);f=C(c);o=c[f//2]if f%2 else .5*(c[f//2-1]+c[f//2]);d=C(e);p=e[d//2]if d%2 else .5*(e[d//2-1]+e[d//2])
  if J(o-p)>.3:continue;
  b=E(y[j:i]+y[i+1:h]);a=C(b);m=b[a//2]if a%2 else .5*(b[a//2-1]+b[a//2]);l=J(y[i]-m)
  if l<=.55:continue;
  k=E((J(x-m)for x in b));q=k[a//2]if a%2 else .5*(k[a//2-1]+k[a//2])
  if l>6*(q+.04):g[i]=True;
 return g
def de(t,y):
 n=C(t)
 if n<=400:return(G(t),G(y),[1]*n);
 d=t[-1]-t[0];e=200 if n>3000 else 400;g=d/e if d>0 else 1;a={}
 for c,f in H(t,y):a.setdefault(int((c-t[0])/g),[]).append((c,f));
 b=E(a);return([I((p[0]for p in a[k]))/C(a[k])for k in b],[bo([p[1]for p in a[k]],.75)for k in b],[float(C(a[k]))for k in b])
def ed(t,y):
 m=C(t)
 if m<12:return(G(y),0);
 def w(c):
  e=[];a=[];d=b=0
  for i in B(m):
   while b<F(m,i+3):insort(a,c[b]);b+=1;
   while d<D(0,i-12):del a[bl(a,c[d])];d+=1;
   e+=[c[i]-bo(a,.8)]
  return e
 b=w(y);o=[r for r in b if r<-.25]
 if C(o)<D(3,.1*m):return(G(y),0);
 d=-bo(o,.5)
 for _ in B(2):
  n=[r for r in b if r<-.6*d]
  if C(n)>=3:d=-bo(n,.5);
 for _ in B(2):
  k=[r for r in b if r<-.5*d];l=[r for r in b if r>=-.5*d]
  if C(k)>=3 and C(l)>=3:
   j=bo(l,.5)-bo(k,.5)
   if j>=.3:d=j;
 if d<.3:return(G(y),0);
 c=[r<-.5*d for r in b];u=I((1 for i in B(m)if c[i]and(i==0 or not c[i-1])));e=[t[i]for i in B(m)if c[i]];v=t[-1]-t[0];s=e[-1]-e[0]if C(e)>=2 else 0
 if u<3 and s<.4*v:return(G(y),0);
 q=[y[i]+(d if c[i]else 0)for i in B(m)];return(q,d)
def es(t,f,g,d):
 e=[[]for _ in B(d)]
 for i,h in H(t,f):e[F(d-1,int(i/g%1*d))]+=[h];
 if any((C(b)<3 for b in e)):return;
 a=[bo(b,.5)for b in e];c=bo(a,.5);a=[m-c for m in a];return a if(D(a)-F(a))/2>=.035 else L
def n(a,d,e):c=C(a);x=e/d%1*c;i=int(x);b=x-i;return a[i]*(1-b)+a[(i+1)%c]*b;
def ds(a,h,l,g):
 m=C(a)
 if m<40 or a[-1]-a[0]<21:return(h,g);
 b=G(h);d=G(g)
 for c,k in((7,7),(1,8)):
  j=[b[i]-bo(b[D(0,i-12):i+13],.5)for i in B(m)];e=es(a,j,c,k)
  if e is L:continue;
  b=[v-n(e,c,f)for v,f in H(b,a)];d=[v-n(e,c,f)for v,f in H(d,l)]
 return(b,d)
def ee(t,y,w):
 n=C(t);a=.5*(t[0]+t[-1])if n else 0;P=[[0]*(n+1)for _ in B(5)];Q=[[0]*(n+1)for _ in B(3)];R=[0]*(n+1)
 for i,(f,d,e)in enumerate(H(t,y,w)):
  c=f-a;R[i+1]=R[i]+e*d*d;b=1
  for k in B(5):
   P[k][i+1]=P[k][i]+e*b
   if k<3:Q[k][i+1]=Q[k][i]+e*b*d;
   b*=c
 return(P,Q,R,a,t,y,w)
def sg(c,a,b):
 return([c[0][k][b]-c[0][k][a]for k in B(5)],[c[1][k][b]-c[1][k][a]for k in B(3)])
def bd(A,b):
 n=C(b);M=[e[:]+[b[i]]for i,e in enumerate(A)]
 for c in B(n):
  a=D(B(c,n),key=lambda r:J(M[r][c]))
  if J(M[a][c])<1e-12:return;
  M[c],M[a]=(M[a],M[c]);d=M[c][c]
  for r in B(n):
   if r!=c and M[r][c]:
    f=M[r][c]/d
    for k in B(c,n+1):M[r][k]-=f*M[c][k];
 return[M[i][n]/M[i][i]for i in B(n)]
def ar(c,l,b):
 return c[2][-1]-I((a*d for a,d in H(l,b)))
def sh(P,Q,a):return([P[0],P[1]-a*P[0],P[2]-2*a*P[1]+a*a*P[0],P[3]-3*a*P[2]+3*a*a*P[1]-a**3*P[0],P[4]-4*a*P[3]+6*a*a*P[2]-4*a**3*P[1]+a**4*P[0]],[Q[0],Q[1]-a*Q[0],Q[2]-2*a*Q[1]+a*a*Q[0]]);
r={4:(0,(((1,),(1,)),((),(0,1)))),5:(0,(((1,),(1,)),((),(0,1)),((),(0,0,1)))),6:(0,(((1,),(1,)),((),(0,0,1)))),7:(0,(((1,),(1,)),((),(1,)))),8:(1,(((1,),(1,),(1,)),((),(0,1),(25,)),((),(),(-25,1)))),9:(1,(((1,),(1,),(1,)),((),(0,1),(25,)))),10:(1,(((1,),(1,),(1,)),((),(),(-25,1)))),11:(0,(((1,),(1,)),((0,1),()),((),(0,1)))),12:(0,(((1,),(1,)),((0,1),()),((),(0,1)),((),(0,0,1)))),3:(2,(((1,),(1,),(1,)),((),(1,),()),((),(),(1,))))};TC={}
def ag(o,m):
 if o in(1,2):
  d,b=(3,(((1,),(1,),(1,)),((),(0,1/m),(1,))))if m>0 else(0,(((1,),(1,)),((),(1,))))
 else:d,b=r[o];
 p=C(b);g=[(a,c,f,j+k,e*l)for a in B(p)for f,i in enumerate(b[a])for j,e in enumerate(i)if e for c in B(a,p)for k,l in enumerate(b[c][f])if l];h=[(a,f,j,e)for a in B(p)for f,i in enumerate(b[a])for j,e in enumerate(i)if e];return(d,g,h,p)
def av(d,o,f,an=L,t=0):
 n=C(d[4]);tc=f-d[3];r=bl(d[4],f)
 if o==0:cq,cr=sg(d,0,n);return([[cq[0]]],[cr[0]]);
 u=(o,t if o in(1,2)else 0);y=TC.get(u)
 if y is L:y=TC[u]=ag(o,t);
 m,aa,z,p=y;l=(0,r,n)if m==0 else(0,r,bl(d[4],f+25),n)if m==1 else(0,r,bl(d[4],an),n)if m==2 else(0,r,bl(d[4],f+t),n);k=[sh(*sg(d,l[i],l[i+1]),tc)for i in B(C(l)-1)];A=[[0]*p for _ in B(p)];b=[0]*p
 for a,c,x,jk,e in aa:A[a][c]+=e*k[x][0][jk];
 for a,x,j,e in z:b[a]+=e*k[x][1][j];
 for a in B(p):
  for c in B(a):A[a][c]=A[c][a];
 if o==2:
  q=lb=lc=w=0
  for i in B(r,n):
   s=d[4][i]
   if s>f+80:break;
   g=exp(-(s-f)/2);h=d[6][i];q+=h*g;lb+=h*g*g;lc+=h*d[5][i]*g;w+=h*g if t<=0 else h*g*F((s-f)/t,1)
  return([[A[0][0],A[0][1],q],[A[0][1],A[1][1],w],[q,w,lb]],[b[0],b[1],lc])
 if o==7:
  lr=mp=mq=0
  for i in B(r,n):
   s=d[4][i]
   if s>f+400:break;
   v=exp(-(s-f)/15);h=d[6][i];lr+=h*v;mp+=h*v*v;mq+=h*d[5][i]*v
  A[0][1]-=lr;A[1][0]=A[0][1];A[1][1]+=mp-2*lr;b[1]-=mq
 return(A,b)
def aa(o,c,h,d,t):
 a=[1]*C(t)
 if o==0:return[a];
 if o in(1,2):
  r=[0 if b<c else 1 if d<=0 or b>=c+d else(b-c)/d for b in t]
  if o==1:return[a,r];
  return[a,r,[exp(-(b-c)/2)if b>=c else 0 for b in t]]
 if o==3:
  return[a,[0 if b<c else(b-c)/d if d>0 and b<c+d else 1 if b<h else 0 for b in t],[1 if b>=h else 0 for b in t]]
 u=[b-c if b>c else 0 for b in t]
 if o==4:return[a,u];
 if o==7:
  return[a,[1-exp(-x/15)for x in u]]
 if o in(9,10,8):
  g=[x if x<25 else 25 for x in u];i=[x-25 if x>25 else 0 for x in u];return[a,g,i]if o==8 else[a,g if o==9 else i]
 f=[x*x for x in u]
 if o==5:return[a,u,f];
 if o==6:return[a,f];
 e=[b-c if b<c else 0 for b in t];return[a,e,u]if o==11 else[a,e,u,f]
def bf(t,y,w,o,l,j,k,i,a,b=L):
 if b is L:b=aa(o,j,k,i,t);
 d=G(y)
 for n,m in H(l,b):
  d=[h-n*p for h,p in H(d,m)]
 c=4*a;f=c*c/6;e=0
 for r,g in H(d,w):
  if-c<r<c:u=r/c;v=1-u*u;e+=g*f*(1-v*v*v);
  else:e+=g*f;
 return e/(a*a)
def cd(t,y,w,o,ad,an,wr,f,dk=4,cs=L):
 m=C(t)
 if m==0:return(L,1e9,1e9);
 if cs is L:cs=aa(o,ad,an,wr,t);
 p=C(cs);k=1.5*f;i=4*f;cw=G(w);l=L
 def x(l):
  a=[0]*m
  for c,b in H(l,cs):
   a=[g+c*d for g,d in H(a,b)]
  return a
 for it in B(dk):
  A=[[0]*p for _ in B(p)];b=[0]*p
  for a,ca in enumerate(cs):
   h=G(map(mul,cw,ca));b[a]=I(map(mul,h,y))
   for c in B(a,p):A[a][c]=A[c][a]=I(map(mul,h,cs[c]));
  nb=bd(A,b)
  if nb is L:
   if l is L:return(L,1e9,1e9);
   break
  l=nb;d=x(l);cw=[e*(1 if(a:=J(n-q))<=k else k/a)for n,q,e in H(y,d,w)]if it<2 else[e*(1-a/i*(a/i))*(1-a/i*(a/i))if(a:=J(n-q))<i else 0 for n,q,e in H(y,d,w)]
 d=x(l);s=1.5*f;j=4*f;jt=j*j/6;hk=.5*s*s;ht=0;z=0
 for n,q,e in H(y,d,w):
  r=n-q;a=r if r>=0 else-r;ht+=e*(.5*r*r if a<=s else s*a-hk)
  if-j<r<j:u=r/j;v=1-u*u;z+=e*jt*(1-v*v*v);
  else:z+=e*jt;
 s2=f*f;return(l,ht/s2,z/s2)
def x(o,l,U):
 if o==5:return l[1]>=0 and l[1]+2*l[2]*U>=0;
 if o==8:return l[1]>=0 and l[2]>=0;
 if o==11:return l[2]>=0;
 return l[2]>=0 and l[2]+2*l[3]*U>=0 if o==12 else l[1]>=0 if o in(4,6,7,9,10)else True
def ce(t,y,w,o,b,e,d,g,j=4,i=L):
 U=t[-1]-b if t else 0
 if i is L:i=aa(o,b,e,d,t);
 l,q,v=cd(t,y,w,o,b,e,d,g,j,i)
 if l is L:return(L,1e9,o,1e9);
 if x(o,l,U):return(l,q,o,v);
 m={5:(6,4),8:(9,10),12:(11,)}.get(o,());a=[(s,h,n,k)for k in m for h,n,s in(cd(t,y,w,k,b,e,d,g,j),)if h is not L and x(k,h,U)]
 if a:f=F(a,key=lambda c:c[0]);return(f[1],f[2],f[3],f[0]);
 p,u,r=cd(t,y,w,0,b,e,d,g,j);return(p,u,0,r)
def bg(o,l,U):
 return bi(o,l,0,L,0,U)-l[0]if o>3 else 0
def dg(t,y,w,o,g,r,k=0):
 pf=ee(t,y,w);q=[(e,x,l)for e,x,l,kh in ac(pf,o,k,g,L)];f=[];h={}
 for _e,a,l in q[:48]:v=aa(o,a,L,k,t);h[a]=v;f+=[(bf(t,y,w,o,l,a,L,k,r,v),a,l)];
 if not f:return;
 f.sort(key=lambda s:s[0]);u=[s for s in f if(bg(o,s[2],t[-1]-s[1])>0 if o>3 else s[2][1]>0)];iw=u if u else f;m=pk([a for _,a,_b in iw],4);p=G(m)
 if m:
  i=g.index(m[0])
  for j in B(D(0,i-1),F(C(g),i+2)):
   if g[j]not in p:p+=[g[j]];
 b=[]
 for a in p:
  l,z,d,dz=ce(t,y,w,o,a,L,k,r,j=2,i=h.get(a))
  if l is L:continue;
  if d==10:d,a=(4,a+25);
  b+=[((0 if(bg(d,l,t[-1]-a)>0 if d>3 else l[1]>0 if d else False)else 1,dz),z,a,l,d)]
 if not b:return;
 n=F(b,key=lambda c:c[0]);return(n[1],n[2],n[3],n[4],m)
def ab(t,y,w,a,b):
 d,f=(bl(t,a),bl(t,b));c,e=(y[d:f],w[d:f]);return(L,0,0)if not c else(g(c,e),I(e),C(c))
def ak(t,y,w,a,b):
 m,e,c=ab(t,y,w,a,b)
 if c>=3 or not t:return(m,e,c);
 f,d=(a,b)
 for _ in B(6):
  g=D(d-f,1);f-=.5*g;d+=.5*g;m,e,c=ab(t,y,w,D(f,t[0]),F(d,t[-1]+1))
  if c>=3:break;
 return(m,e,c)
def bh(t,y,w,a,b,f):
 c=0;d=0
 for g,e in H(y[bl(t,a):bl(t,b)],w[bl(t,a):bl(t,b)]):
  c+=e
  if g>f:d+=e;
 return d/c if c>0 else 0
def bp(e,p):
 if not e:return p;
 f=F((s[0]for s in e));a=E(e,key=lambda s:s[1]);g=F(B(C(a)),key=lambda i:a[i][0]);b=g
 while b>0 and a[b-1][0]<=f+3:b-=1;
 d=g
 while d<C(a)-1 and a[d+1][0]<=f+3:d+=1;
 k=0;h=0
 for c,o in a[b:d+1]:j=exp(f-c);k+=j*o;h+=j;
 if h<=0:return F(e)[1];
 l=k/h;m=a[d][1]-a[b][1];n=.65 if m<=10 else 0;return l+n*(a[g][1]-l)
def ah(q,r):
 if not q:return r;
 m={}
 for c,o in q:
  if o not in m or c<m[o]:m[o]=c;
 d=E(m.items());i=F(B(C(d)),key=lambda k:d[k][1]);g,j=d[i]
 if 0<i<C(d)-1:
  f,l=d[i-1];h,n=d[i+1];e=(f-g)*(f-h)*(g-h)
  if e!=0:
   a=(h*(j-l)+g*(l-n)+f*(n-j))/e;b=(h*h*(l-j)+g*g*(n-l)+f*f*(j-n))/e
   if a>0:
    p=-b/(2*a)
    if f<=p<=h:return p;
 return g
def z(c,l,d,a,b):
 if c in(11,12):e=l[1]*D(0,d-a);return F(60,7.5*(e/(3*b))**2);
 return 0
def cf(t,y,w,o,q,v,k,r=False):
 x=ee(t,y,w);p=[];m={};a={};u={}
 for b,d in o:
  h=ac(x,b,d,q,v);a[b,d]={f:(e,l,n)for e,f,l,n in h}
  if h:u[b,d]=h[0][1];
 for f in q:
  s=[(a[b,d][f][0],b,d)for b,d in o if f in a[b,d]]
  if not s:continue;
  g=F((e for e,_,_ in s));j=D(16*k*k,.12*g);i=L
  for b,d in o:
   if f not in a[b,d]:continue;
   e,l,n=a[b,d][f]
   if e>g+j and u.get((b,d))!=f:continue;
   c=bf(t,y,w,b,l,f,n,d,k)+z(b,l,f,t[0],k)
   if r and((b,d)not in m or c<m[b,d]):m[b,d]=c;
   if i is L or c<i[0]:i=(c,f);
  if i is not L:p+=[i];
 return(p,m)if r else p
def et(t,y,w,m,d,e,f,u=2,o=L):
 if C(d)>18:
  g=cf(t,y,w,m,d,e,f)
  if g:
   p,i=F(g);q=K((c for c,b in g if c<=p+3));h=[c for c in d if J(c-i)<=12 or c in q or(o is not L and J(c-o)<=10)]
   if C(h)<9:h=E(d,key=lambda c:J(c-i))[:9];
   d=aj(h,20)
 n=[]
 for b in d:
  a=[(r+z(k,l,b,t[0],f),b+25 if k==10 else b)for j,s in m for l,v,k,r in(ce(t,y,w,j,b,D(e,b+.5)if j==3 and e is not L else e,s,f,u),)if l is not L]
  if a:n+=[F(a,key=lambda c:c[0])];
 return n
def ac(g,f,i,h,d):
 a=[(ar(g,l,b),c,l,e)for c in h for e in(D(d,c+.5)if f==3 and d is not L else d,)for A,b in(av(g,f,c,e,i),)for l in(bd(A,b),)if l is not L];a.sort(key=lambda s:s[0]);return a
def q(s,t,y,w,i,g,r,n,m,f,h,e):
 k=ac(s,i,n,g,r);a=[]
 for u,d,l,q in k[:4*e]:c=bf(t,y,w,i,l,d,q,n,m)+z(i,l,d,t[0],m);a+=[(c,d)];
 if not a:return(G(g),1e9);
 a.sort();p=a[0][0];b={d for c,d in a if c<=p+h}|{d for c,d in a[:f]}
 if C(b)>e:
  b=K((d for c,d in a[:e]))
 o=g.index(a[0][1])
 for j in B(D(0,o-1),F(C(g),o+2)):b.add(g[j]);
 return([d for d in g if d in b],p)
def af(n,t,y,w,f,i,j,h,e,c,m):
 a=[];b,o=q(n,t,y,w,f,j,h,i,e,14,7,c)
 for d in b:
  l,p,g,k=ce(t,y,w,f,d,h,i,e,m)
  if l is L:continue;
  a+=[(k+z(g,l,d,t[0],e),d+25 if g==10 else d)]
 return(a,o)
def ae(b,f):
 if not b:return f;
 g=F((c for c,_ in b));e=a=0
 for c,h in b:
  if c-g<=6:d=exp(-(c-g)/2);e+=d*h;a+=d;
 return e/a if a>0 else f
def ad(b,a):
 if C(b)<=3:return b;
 d=E(a,key=lambda k:a[k])[:3];return[c for c in b if c in d]or b
def ef(tf,yf,o,p,m,wr,t,r,y,u,aq=L):
 j=[(l,0)for l in(4,5,6,7,8,11,12)]if o>3 else[(l,w)for l in(1,2)for w in(0,1.5,4)]if o in(1,2)else[(3,w)for w in(0,1.5,3)];k=p;e=G(aq)if aq else[x for x in r if p-40<=x<=p+20]
 if o==3 and m is not L:
  e=[x for x in e if x<m-.5]
 d=o>3
 if e:
  if d:
   g=[];ac=ee(r,y,u);f={}
   for l,v in j:
    a,f[l,v]=af(ac,r,y,u,l,v,e,m,t,24,2)
    if a:g+=[F(a)];
   k=ae(g,p);j=ad(j,f)
  else:
   gv=et(r,y,u,j,e,m,t,u=2,o=p);k=bp(gv,p)
   if C(j)>3:j=ad(j,cf(r,y,u,j,e,m,t,r=True)[1]);
 lo,z=(k-50,k+35)if d else(k-45,k+25);b,q=(tf,yf);pb=400 if C(b)>8000 else 600
 if C(b)>pb:
  kf=aj(G(B(C(b))),pb);b=[b[i]for i in kf];q=[q[i]for i in kf]
 ww=[1]*C(b);e=[]
 for i,ti in enumerate(b):
  if lo<=ti<=z:
   e+=[ti]
   if i+1<C(b)and b[i+1]<=z:e+=[.5*(ti+b[i+1])];
 if not e:return k;
 s=96 if d else 48
 if d:
  gx=lo;h=[];n=.75 if b[-1]-b[0]<=1500 else 1.25
  while gx<=z:h+=[gx];gx+=n;
  e=E(K(e)|K(h));s=160 if b[-1]-b[0]<=1500 else 120
 e=aj(e,s)
 if d:
  g=[];aa=ee(b,q,ww)
  for l,v in j:
   a=af(aa,b,q,ww,l,v,e,m,t,32,3)[0]
   if a:
    g+=[(F((c for c,_ in a)),ah(a,k))]
  return ae(g,k)
 return bp(et(b,q,ww,j,e,m,t,u=2,o=p),k)
def bi(o,l,c,e,b,d):
 a=aa(o,c,e,b,[d]);return I((l[j]*a[j][0]for j in B(C(l))))
def iu(g,d,a,n):
 if C(d)<9:return;
 m=bo(a[:-6],.5)if C(a)>12 else bo(a,.5);h=m+D(.16,2.6*n);w=m+D(.08,1.3*n)
 for k in(2,3,4,5):
  b=a[-k:];p=bo(b,.5)
  if p<=h:continue;
  if I((v>w for v in b))<k-1:continue;
  if I((v>h for v in b))<2:continue;
  r=a[D(0,C(a)-k-3):-k]
  if r and bo(r,.5)>h+.25*n:continue;
  c=d[-k];f=k
  while f<6 and C(d)>f and(a[-f-1]>h):f+=1;c=d[-f];
  o=bl(g,c)
  if o==0:continue;
  t=g[o-1];y=C(g)-o;z=g[-1]-.5*(t+c)<7 or(y<=6 and g[-1]-c<14)
  if not z:continue;
  s=False;e=d[:-k];u=a[:-k];q=-1e+18
  for i in B(C(e)):
   if u[i]<p-.1 or e[i]<q+2:continue;
   q=e[i];j=br(e,e[i]+10);l=u[i:j];l=aj(l,60)
   if C(l)>=3 and bo(l,.5)>=p-.1:s=True;break;
  if s:continue;
  x=c-t
  if x>=3 and b[0]>=D(b)-1e-09 and(b[-1]<m+.55*(b[0]-m)):continue;
  return c
 return
def j(t,v):
 h,d,k,n,u,f,m,e,x,c=y(t,v)
 if k is L or c<=0 or C(m)>600:return(h,d);
 o,q,w,p,l=k;g=[u[j]-(c if f[j]else 0)-bi(o,l,q,w,p,n[j])<-.5*c for j in B(C(n))]
 if I((a!=b for a,b in H(g,f)))<4:return(h,d);
 s=iter(g);r=[e[i]+c if not x[i]and next(s)else e[i]for i in B(C(m))];return y(t,v,r,c)[:2]
def an(d,e,b,a=L):
 for c in d:
  g,f=a(c)if a else c
  if all((J(g-(a(p)if a else p)[0])>3 or J(f-(a(p)if a else p)[1])>3 for p in b)):b+=[c];
  if C(b)>=e:break;
 return b
def aj(X,n):
 if C(X)>n:
  a=C(X)/n;return[X[int(i*a)]for i in B(n)]
 return X
def ao(a,b,e,d):
 c=a.index(d)
 for j in B(D(0,c-1),F(C(a),c+2)):
  if a[j]not in b:b.add(a[j]);e+=[a[j]];
def pk(b,c):
 a=[]
 for d in b:
  if all((J(d-r)>6 for r in a)):a+=[d];
  if C(a)>=c:break;
 return a
def ap(h,l,k,c,b,f,d):
 g=[]
 for a in l:
  i,p,n=h(a-c,a);j,o,m=h(a,a+b)
  if i is L or j is L or n<3 or(m<3):continue;
  g+=[(f*(j-i),a)]
 g.sort(key=lambda s:-s[0]);return pk([a for e,a in g if e>=D(.1,2.2*k)],d)
def y(t,v,dx=L,hn=0):
 n=C(t);y=[log(D(vi,1e-12))for vi in v];am=er(t,y);k=[x for x,m in H(t,am)if m];ya=[x for x,m in H(y,am)if m]
 if C(k)<15 or k[-1]-k[0]<14:return(4,L,L,[],[],[],k,ya,[],0);
 el,ex=ed(k,ya)if dx is L else(dx,hn);gl=dr(k,el);h=[x for x,g in H(k,gl)if not g];u=[x for x,g in H(el,gl)if not g]
 if C(h)<10:return(4,L,L,h,u,[],k,ya,gl,ex);
 at,ay,aw=de(h,u);ay,u=ds(at,ay,h,u);A0,T=(at[0],at[-1])
 def AB(a,b):return ab(at,ay,aw,a,b);
 def AK(a,b):return ak(at,ay,aw,a,b);
 def BH(a,b,c):return bh(at,ay,aw,a,b,c);
 def CE(o,d,c,a,b):return ce(at,ay,aw,o,d,c,a,aa,j=b);
 db=[b-a for a,b,x,z in H(u,u[1:],h,h[1:])if z-x<=3];hy=db if C(db)>=8 else[b-a for a,b in H(u,u[1:])];md=bo(hy,.5);aa=D(.02,1.15*1.4826*bo([J(d-md)for d in hy],.5)/sqrt(2));nu,cu,om=cd(at,ay,aw,0,A0,L,0,aa);cl=iu(k,h,u,aa);cm=[x for x in at if(i:=bl(k,x))>=6 and C(k)-i>=7 and(k[i-1]-k[0]>=10)and(k[-1]-k[i]>=14)];ej=72 if C(at)>250 or T-A0>1500 else 100;aq=aj(cm,ej);dc,al=(3,L);au=L
 if aq:
  cs=[(r[0],r[1],r[2],j,ic,r[4])for ic,nx in((1,(0,1.5,4)),(2,(0,2.5)))for j in nx for r in(dg(at,ay,aw,ic,aq,aa,k=j),)if r];ac=F(cs,key=lambda c:c[0])if cs else L;w=ac[:5]if ac else L;co=ac[5]if ac else[];zs=[(r[0],r[1],r[2],r[3])for o in(4,5,6,7,8)for r in(dg(at,ay,aw,o,aq,aa),)if r];z=F(zs,key=lambda c:c[0])if zs else L
  if w is not L:
   ey=[];eh=K()
   for mv in co:ao(aq,eh,ey,mv);
   for ad in ap(AB,aq,aa,25,12,1,8):ao(aq,eh,ey,ad);
   sm=[bo(ay[D(0,i-1):i+2],.5)for i in B(C(ay))];fq=bo(sm,.5);ie=fq+.35*(bo(sm,.9)-fq);dd=[];fg=L
   for i in B(1,C(at)):
    if sm[i-1]<=ie<sm[i]:
     fg=at[i]
     if fg not in eh:eh.add(fg);ey+=[fg];
    elif sm[i-1]>ie>=sm[i]and fg is not L:dd+=[(fg,at[i])];fg=L;
   dn=[x for x in at if F(ey)+1<x<=T-.5];dn=aj(dn,36 if T-A0<=1500 else 28);dn=E(K(dn)|K(ap(AB,aq,aa,12,25,-1,6)));ki=ee(at,ay,aw);ae=[(ar(ki,l,b),e,f,l)for e in ey for f in dn if f>e+.5 for A,b in(av(ki,3,e,f,0),)for l in(bd(A,b),)if l is not L and l[1]>.05];ae.sort(key=lambda s:s[0]);jg=[(bf(at,ay,aw,3,l,e,f,0,aa),e,f)for _e,e,f,l in ae[:72]];jg.sort();ai=an([(e,f)for _c,e,f in jg],12,[]);ai=an(dd,16,ai);ig=[(dz,bj,e,l,f,j)for e,f in ai for j in(0,2)for l,bj,nc,dz in(CE(3,e,f,j,3),)if l is not L];fh=[x for x in ig if x[3][1]>.08 and x[3][2]<.65*x[3][1]];ba=[(kj[1],kj[2],kj[3],kj[4],kj[5])for kj in an(E(fh if fh else ig),3,[],a=lambda kj:(kj[2],kj[4]))]
   for hl in ba:
    bj,e,l,f,j=hl;ax=aj([x for x in at if e+1<=x<=T-.5],28);ji=[(bf(at,ay,aw,3,ft,e,jp,0,aa),jp)for jp in ax for A,b in(av(ki,3,e,jp,0),)for ft in(bd(A,b),)if ft is not L]
    if ji:
     ob=F(ji)[1];ax=aj([x for x in ax if J(x-ob)<=12]or ax,8)
    en=[(mj,jp)for jp in ax for ft,ii,nc,mj in(CE(3,e,jp,j,2),)if ft is not L]
    if en:f=bp(en,f);
    l,bj,nc,oc=CE(3,e,f,j,3)
    if l is L:continue;
    q,mg,mi=AB(D(A0,e-45),e);cv,op,od=AB(e,f);df,oe,of=AK(f+.6*(T-f),T+1)
    if q is L or cv is L or df is L:continue;
    bb=cv-q;se=1.25*aa*sqrt(1/D(mi,1)+1/D(od,1));j0,j1=(bl(at,e),bl(at,f));im=ay[j0:j1];jk=bo(im,.75)if im else cv;fr=jk-q;eb=(df-q)/fr if fr>0 else 1;i0,i1=(bl(h,e),bl(h,f));az=[h[i]for i in B(i0,i1)if u[i]>q+.35*bb];hr=C(h)-i1;fe=BH(e,f,q+.4*bb);hb=ay[bl(at,D(A0,e-35)):j0];hs=bo(hb,.75)if C(hb)>=5 else q;io=(f-e)/3;fu,oq,mw=AK(e,e+io);fj,ot,oa=AK(f-io,f);ir,ou,og=AK(e+2,e+7);eo=G(H(h[i0:i1],u[i0:i1]));jl,jm=D(eo,key=lambda p:p[1])if eo else(e,q);gb=L not in(fu,fj,ir)and fu-fj>=.5*bb and(jm>=q+.7*bb)and(jl<=e+.3*(f-e))and(fj<q+.5*bb)and(ir<q+.4*bb);nz=C(az);sp=az[-1]-az[0]if nz>=2 else 0;hu=nz>=2 and(sp>=1.5 or(nz>=3 and sp>=1)or(fe>=.9 and bb>=.3));kr=BH(D(A0,e-90),e,q+.5*bb)
    if cu-bj>=13 and bb>=D(.16,3*se)and(kr<=.4)and(l[1]>.1)and(eb<=.58)and(cv-df>=.35*bb)and(cv>=hs+D(.03,.12*bb))and(1<=f-e<=120)and hu and(hr>=2)and(fe>=.5)and(not gb)and(w is L or bj<=w[0]+10):au=(2,3,e,f,j,l,bj);break;
  def dy(d,a):b=AB(A0-1,a)[1];c=AB(a,T+1)[1];return b>0 and c>0 and(d>=D(.13,3.5*(1.4*aa*sqrt(1/b+1/c))));
  if au is L:
   bu=False;bk=False
   if w is not L:
    bj,e,l,j,ov=w;q,mg,lh=AB(A0-1,e);bs,na,li=AB(e+j,T+1)
    if cu-bj>=15 and l[1]>0 and dy(l[1],e)and(q is not L)and(bs is not L)and(bs-q>=.5*l[1])and(BH(e+j,T+1,l[0]+.5*l[1])>=.55):bu=True;
   if z is not L:
    bj,e,l,o=z;U=T-e;fc=bg(o,l,U);iq=T-D(3,U/3);fv,ow,ox=AB(iq,T+1)
    if cu-bj>=15 and fc>0 and dy(fc,e)and(BH(iq,T+1,l[0]+.5*fc)>=.5 or(fv is not L and fv>=l[0]+.5*fc)):bk=True;
   if bu or bk:
    def jh(a,d):
     b=T-a;c,f,i=AK(a+d*b,a+(d+.3)*b);e,g,h=AK(T-b/3,T+1);return(0,1)if c is L or e is L else(e-c,1.4*aa*sqrt(1/D(f,1e-09)+1/D(g,1e-09)))
    fx,kv=jh(w[1]+w[3],0)if bu else(0,1);gc=w[2][1]if bu else 0;fs=bg(z[3],z[2],T-z[1])if bk else 0;ca=0
    if bk:
     def mc(o,l,a):return bi(o,l,a,L,0,T)-bi(o,l,a,L,0,a+.6*(T-a));
     ca=mc(z[3],z[2],z[1])
     for kd,ah in((5,6),(4,8)):
      b2,c2,oi,lf=CE(kd,z[1],L,0,3)
      if b2 is not L and c2<=z[0]+ah:ca=D(ca,mc(oi,b2,z[1]));
    af=ca>=.16*fs;be=bk and(not bu or(af and fx>=D(.1,2.2*kv,.15*gc))or(z[0]<=w[0]-3 and ca>=.05*fs)or(w[0]>z[0]-6 and af and(fx>=D(.07,1.5*kv))));au=(1,w[4],w[1],L,w[3],w[2],w[0])if bu and(not be)else(0,z[3],z[1],L,0,z[2],z[0])
  if au is not L:
   me,o,e,f,j,l,bj=au
   if me==1:
    ii=bl(k,e);bz=e-k[ii-1]if ii else 0
    if bz>=3:
     ff=G(H(h[bl(h,e):br(h,e+5)],u[bl(h,e):br(h,e+5)]))
     if C(ff)>=3:
      eq=ff[0][1];kw=[p[1]for p in ff[1:]];fa=u[:bl(h,e)];q=bo(fa[-12:],.5)if fa else l[0]
      if eq>=D((p[1]for p in ff))-1e-09 and bo(kw,.5)<eq-.4*D(.05,eq-q):
       bs,_w,_n=AB(e+6,T+1)
       if bs is L or bs-l[0]<D(.13,3.5*aa):au=L;
   if au is not L:al=ef(h,u,o,e,f,j,aa,at,ay,aw,aq);al=F(D(al,t[0]),t[-1]);dc=me;
 if au is not L:
  ny,ih,lw,lf,lx,kl,ii=au;ag=al if al is not L else lw;km,ly,kn,lz=CE(ih,ag,lf,lx,3);cj=(kn,ag,lf,lx,km)if km is not L else(ih,lw,lf,lx,kl)
 else:cj=(0,A0,L,0,nu);
 ga=[a!=b for a,b,g in H(el,ya,gl)if not g]
 if cl is not L:
  bq=False
  if au is not L and al is not L and(al<cl-5):
   me,o,e,f,j,l,bj=au;mz,ly,mf,lz=CE(o,al,f,j,3)
   if mz is not L:l,o,e=(mz,mf,al);
   lg=l[1]if o in(1,3,2)else bg(o,l,T-e);ij=al+.5*(cl-al);ec,_w,_n=AB(al,ij);do,_w,_n=AB(ij,cl);ko=bi(o,l,e,f,j,cl)-l[0]
   if ec is not L and do is not L and(lg>0)and(ec>=l[0]+.12*lg)and(do>=l[0]+.28*lg)and(ko>=.18*lg):bq=True;
  if not bq:return(4,L,cj,h,u,ga,k,ya,gl,ex);
 return(dc,al,cj,h,u,ga,k,ya,gl,ex)
def a():
 e=os.environ.get('MAKEFUN_INPUT_DIR','/input');c=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 try:h=E(os.listdir(e));
 except OSError:return;
 os.makedirs(c,exist_ok=True)
 for a in h:
  if a.endswith('.in'):
   b=json.load(open(os.path.join(e,a)));g,d=j(G(map(float,b['timestamps'])),G(map(float,b['values'])));i={'label':('sustained_rise','step_stable','spike_recovery','no_change','insufficient_data')[g],'onset_time':round(d,4)if d is not L else L}
   with open(os.path.join(c,a[:-3]+'.out'),'w')as f:f.write(json.dumps(i)+'\n');
if __name__=='__main__':a();
