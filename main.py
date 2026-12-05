from bisect import bisect_left as bl,bisect_right as br;from math import exp,log,sqrt;import json;import os;dt=1;bv=3;dh=.65
def af(xs):
 s=sorted(xs);n=len(s)
 if n==0:return 0;
 m=n//2;return s[m]if n%2 else .5*(s[m-1]+s[m])
def bo(xs,q):
 s=sorted(xs);n=len(s)
 if n==1:return s[0];
 lj=q*(n-1);lo=int(lj)
 if lo+1>=n:return s[-1];
 return s[lo]*(1-(lj-lo))+s[lo+1]*(lj-lo)
def he(ys,ws):
 hw=sorted(zip(ys,ws));fc=sum(ws)
 if fc<=0:return af(ys);
 ml=0
 for y,w in hw:
  ml+=w
  if ml>=.5*fc:return y;
 return hw[-1][0]
def gd(xs,ys):
 n=len(xs)
 if n<4:return 0;
 def hv(v):
  dj=sorted(range(n),key=lambda i:v[i]);r=[0]*n;i=0
  while i<n:
   j=i
   while j+1<n and v[dj[j+1]]==v[dj[i]]:j+=1;
   nv=.5*(i+j)+1
   for k in range(i,j+1):r[dj[k]]=nv;
   i=j+1
  return r
 rx,ry=(hv(xs),hv(ys));mx=sum(rx)/n;my=sum(ry)/n;kx=sum(((a-mx)*(b-my)for a,b in zip(rx,ry)));jn=sqrt(sum(((a-mx)**2 for a in rx))*sum(((b-my)**2 for b in ry)));return kx/jn if jn>0 else 0
def dq(t,y,cz,di,ky):
 n=len(t)
 if len(cz)<=2:return True;
 iv=set(cz);bt=[t[i]for i in cz];by=[y[i]for i in cz];at=[t[i]for i in di];lk=sorted(by);eg=max((lk[i+1]-lk[i]for i in range(len(lk)-1)),default=0);sp=gd(bt,by);da=min(bt)<max(at)and max(bt)>min(at)and any((min(at)<x<max(at)for x in bt))and any((min(bt)<x<max(bt)for x in at))
 if sp>=.8 and eg<.55 and(not da):return False;
 if max(by)-min(by)<.4 and len(cz)>=6 and(max(bt)-min(bt)>=10)and(max(at)-min(at)>=14)and(len(di)>=7)and(ky<1.9)and(not da):return False;
 gg=[];jo=0
 for i in range(n):
  if i in iv:jo+=1;
  elif jo:gg.append(jo);jo=0;
 if jo:gg.append(jo);
 hh=af(gg)if gg else 0;return len(gg)<=8 or ky>=2.2 or hh>=2.5
def er(t,y):
 n=len(t)
 if n<4:return[True]*n;
 dj=sorted(range(n),key=lambda i:y[i]);sy=[y[i]for i in dj];ae=[]
 for s in range(n-1):
  g=sy[s+1]-sy[s]
  if g>=.7 and n-(s+1)>=5:ae.append((g,s));
 ae.sort(reverse=True)
 for ky,s in ae[:3]:
  cz=dj[:s+1];di=dj[s+1:]
  if dq(t,y,cz,di,ky):
   iv=set(cz);return[i not in iv for i in range(n)]
 return[True]*n
def dr(t,y):
 n=len(t);g=[False]*n
 def hg(lp):
  s=sorted(lp);ln=len(s);h=ln//2;return s[h]if ln%2 else .5*(s[h-1]+s[h])
 for i in range(n):
  lo=i-3 if i>=3 else 0;hi=i+4 if i+4<=n else n
  if lo==i or hi==i+1:continue;
  jz=y[lo:i];ia=y[i+1:hi]
  if abs(hg(jz)-hg(ia))>.3:continue;
  nb=jz+ia;m=hg(nb);mn=abs(y[i]-m)
  if mn<=.55:continue;
  ne=hg([abs(x-m)for x in nb])
  if mn>6*(ne+.04):g[i]=True;
 return g
def de(t,y):
 n=len(t)
 if n<=400:return(list(t),list(y),[1]*n);
 hj=t[-1]-t[0];bw=hj/400 if hj>0 else 1;fd={}
 for ti,yi in zip(t,y):
  k=int((ti-t[0])/bw)if bw>0 else 0;fd.setdefault(k,[]).append((ti,yi))
 bt,by,ka=([],[],[])
 for k in sorted(fd):
  la=fd[k];bt.append(sum((p[0]for p in la))/len(la));by.append(bo([p[1]for p in la],.75));ka.append(float(len(la)))
 return(bt,by,ka)
def ed(t,y):
 m=len(t)
 if m<12:return(list(y),0);
 def gf(yy):
  bc=[]
  for i in range(m):lo=max(0,i-12);hi=min(m,i+3);bc.append(yy[i]-bo(yy[lo:hi],.8));
  return bc
 bm=gf(y);mm=[r for r in bm if r<-.25]
 if len(mm)<max(3,.1*m):return(list(y),0);
 d=-af(mm)
 for _ in range(2):
  kb=[r for r in bm if r<-.6*d]
  if len(kb)>=3:d=-af(kb);
 for _ in range(2):
  kc=[r for r in bm if r<-.5*d];ke=[r for r in bm if r>=-.5*d]
  if len(kc)>=3 and len(ke)>=3:
   ib=af(ke)-af(kc)
   if ib>=.3:d=ib;
 if d<.3:return(list(y),0);
 ll=[bm[i]<-.5*d for i in range(m)];gh=0;jq=False;fk=[]
 for i in range(m):
  if ll[i]:
   fk.append(t[i])
   if not jq:gh+=1;
  jq=ll[i]
 hj=t[-1]-t[0];gi=fk[-1]-fk[0]if len(fk)>=2 else 0
 if gh<3 and gi<.4*hj:return(list(y),0);
 nd=[y[i]+(d if ll[i]else 0)for i in range(m)];return(nd,d)
def es(t,bm,bx,eu):
 fd=[[]for _ in range(eu)]
 for ti,ri in zip(t,bm):ph=ti/bx%1;fd[min(eu-1,int(ph*eu))].append(ri);
 if any((len(b)<3 for b in fd)):return;
 cg=[af(b)for b in fd];c=af(cg);cg=[m-c for m in cg]
 if(max(cg)-min(cg))/2<.035:return;
 return cg
def cb(cg,bx,ti):nb=len(cg);x=ti/bx%1*nb;i=int(x);jr=x-i;return cg[i]*(1-jr)+cg[(i+1)%nb]*jr;
def ds(at,ay,tf,yf):
 m=len(at)
 if m<40 or at[-1]-at[0]<21:return(ay,yf);
 bm=[]
 for i in range(m):lo=max(0,i-12);hi=min(m,i+13);bm.append(ay[i]-af(ay[lo:hi]));
 js=list(ay);lm=list(yf)
 for bx,eu in((7,7),(1,8)):
  cg=es(at,bm,bx,eu)
  if cg is None:continue;
  js=[js[i]-cb(cg,bx,at[i])for i in range(m)];lm=[lm[i]-cb(cg,bx,tf[i])for i in range(len(tf))];bm=[]
  for i in range(m):lo=max(0,i-12);hi=min(m,i+13);bm.append(js[i]-af(js[lo:hi]));
 return(js,lm)
class ee:
 def __init__(bn,t,y,w):
  bn.t=t;bn.y=y;bn.w=w;n=len(t);bn.tref=.5*(t[0]+t[-1])if n else 0;bn.P=[[0]*(n+1)for _ in range(5)];bn.Q=[[0]*(n+1)for _ in range(3)]
  for i in range(n):
   ti,yi,wi=(t[i],y[i],w[i]);c=ti-bn.tref;cp=1
   for k in range(5):
    bn.P[k][i+1]=bn.P[k][i]+wi*cp
    if k<3:bn.Q[k][i+1]=bn.Q[k][i]+wi*cp*yi;
    cp*=c
 def seg(bn,a,b):
  P=[bn.P[k][b]-bn.P[k][a]for k in range(5)];Q=[bn.Q[k][b]-bn.Q[k][a]for k in range(3)];return(P,Q)
 def idx(bn,ad):return bl(bn.t,ad);
def bd(A,b):
 n=len(b);M=[ma[:]+[b[i]]for i,ma in enumerate(A)]
 for c in range(n):
  lq=max(range(c,n),key=lambda r:abs(M[r][c]))
  if abs(M[lq][c])<1e-12:return;
  M[c],M[lq]=(M[lq],M[c]);d=M[c][c]
  for r in range(n):
   if r!=c and M[r][c]!=0:
    f=M[r][c]/d
    for k in range(c,n+1):M[r][k]-=f*M[c][k];
 return[M[i][n]/M[i][i]for i in range(n)]
def av(pf,o,ad,an=None,wr=0):
 n=len(pf.t);tc=ad-pf.tref;i0=pf.idx(ad);cq,cr=pf.seg(0,n)
 if o=='const':return([[cq[0]]],[cr[0]]);
 if o in('step','stepov'):
  P,Q=pf.seg(i0,n)
  if wr<=0:s1,s2,sy=(P[0],P[0],Q[0]);
  else:i1=pf.idx(ad+wr);Pm,Qm=pf.seg(i0,i1);Pa,Qa=pf.seg(i1,n);s1=Pa[0]+(Pm[1]-tc*Pm[0])/wr;s2=Pa[0]+(Pm[2]-2*tc*Pm[1]+tc*tc*Pm[0])/(wr*wr);sy=Qa[0]+(Qm[1]-tc*Qm[0])/wr;
  if o=='step':return([[cq[0],s1],[s1,s2]],[cr[0],sy]);
  sg=lb=lc=ld=0
  for i in range(i0,n):
   ti=pf.t[i]
   if ti>ad+80:break;
   g=exp(-(ti-ad)/2);wi=pf.w[i];sg+=wi*g;lb+=wi*g*g;lc+=wi*pf.y[i]*g
   if wr<=0:ld+=wi*g;
   else:ld+=wi*g*min((ti-ad)/wr,1);
  return([[cq[0],s1,sg],[s1,s2,ld],[sg,ld,lb]],[cr[0],sy,lc])
 if o in('rise1','rise2','rise2a'):
  P,Q=pf.seg(i0,n);U=[0]*5;U[0]=P[0];U[1]=P[1]-tc*P[0];U[2]=P[2]-2*tc*P[1]+tc*tc*P[0];U[3]=P[3]-3*tc*P[2]+3*tc*tc*P[1]-tc**3*P[0];U[4]=P[4]-4*tc*P[3]+6*tc*tc*P[2]-4*tc**3*P[1]+tc**4*P[0];V1=Q[1]-tc*Q[0];V2=Q[2]-2*tc*Q[1]+tc*tc*Q[0]
  if o=='rise1':return([[cq[0],U[1]],[U[1],U[2]]],[cr[0],V1]);
  if o=='rise2a':return([[cq[0],U[2]],[U[2],U[4]]],[cr[0],V2]);
  return([[cq[0],U[1],U[2]],[U[1],U[2],U[3]],[U[2],U[3],U[4]]],[cr[0],V1,V2])
 if o in('kink1','kink2'):
  Pp,Qp=pf.seg(0,i0);P,Q=pf.seg(i0,n);A0=Pp[0];A1=Pp[1]-tc*Pp[0];A2=Pp[2]-2*tc*Pp[1]+tc*tc*Pp[0];B1=P[1]-tc*P[0];B2=P[2]-2*tc*P[1]+tc*tc*P[0];B3=P[3]-3*tc*P[2]+3*tc*tc*P[1]-tc**3*P[0];B4=P[4]-4*tc*P[3]+6*tc*tc*P[2]-4*tc**3*P[1]+tc**4*P[0];VA=Qp[1]-tc*Qp[0];mo=Q[1]-tc*Q[0];nf=Q[2]-2*tc*Q[1]+tc*tc*Q[0]
  if o=='kink1':return([[cq[0],A1,B1],[A1,A2,0],[B1,0,B2]],[cr[0],VA,mo]);
  return([[cq[0],A1,B1,B2],[A1,A2,0,0],[B1,0,B2,B3],[B2,0,B3,B4]],[cr[0],VA,mo,nf])
 if o=='spike':i2=pf.idx(an);P1,Q1=pf.seg(i0,i2);P2,Q2=pf.seg(i2,n);return([[cq[0],P1[0],P2[0]],[P1[0],P1[0],0],[P2[0],0,P2[0]]],[cr[0],Q1[0],Q2[0]]);
 if o=='rise3':
  P,Q=pf.seg(i0,n);lr=mp=mq=0
  for i in range(i0,n):
   ti=pf.t[i]
   if ti>ad+400:break;
   e1=exp(-(ti-ad)/15);wi=pf.w[i];lr+=wi*e1;mp+=wi*e1*e1;mq+=wi*pf.y[i]*e1
  sg=P[0]-lr;lb=P[0]-2*lr+mp;lc=Q[0]-mq;return([[cq[0],sg],[sg,lb]],[cr[0],lc])
 if o in('rise4','rise4a','rise4b'):
  ik=pf.idx(ad+25);Pa,Qa=pf.seg(i0,ik);Pb,Qb=pf.seg(ik,n);ng=Pa[1]-tc*Pa[0];nh=Pa[2]-2*tc*Pa[1]+tc*tc*Pa[0];ls=Pb[1]-tc*Pb[0];ni=Pb[2]-2*tc*Pb[1]+tc*tc*Pb[0];nj=Qa[1]-tc*Qa[0];nk=Qb[1]-tc*Qb[0];K=25;fn=ng+K*Pb[0];fo=ls-K*Pb[0];gq=nh+K*K*Pb[0];gr=ni-2*K*ls+K*K*Pb[0];ev=K*(ls-K*Pb[0]);gs=nj+K*Qb[0];gt=nk-K*Qb[0]
  if o=='rise4a':return([[cq[0],fn],[fn,gq]],[cr[0],gs]);
  if o=='rise4b':return([[cq[0],fo],[fo,gr]],[cr[0],gt]);
  return([[cq[0],fn,fo],[fn,gq,ev],[fo,ev,gr]],[cr[0],gs,gt])
 raise ValueError(o)
def mk(o,ad,an,wr,ti):
 if o=='const':return(1,);
 if o=='step':
  if ti<ad:r=0;
  elif wr<=0 or ti>=ad+wr:r=1;
  else:r=(ti-ad)/wr;
  return(1,r)
 if o=='stepov':
  if ti<ad:return(1,0,0);
  r=1 if wr<=0 or ti>=ad+wr else(ti-ad)/wr;return(1,r,exp(-(ti-ad)/2))
 if o=='rise1':
  return(1,ti-ad if ti>ad else 0)
 if o=='kink1':
  u=ti-ad;return(1,u if u<0 else 0,u if u>0 else 0)
 if o=='kink2':
  u=ti-ad;return(1,u if u<0 else 0,u if u>0 else 0,u*u if u>0 else 0)
 if o=='rise2':
  u=ti-ad if ti>ad else 0;return(1,u,u*u)
 if o=='rise2a':
  u=ti-ad if ti>ad else 0;return(1,u*u)
 if o=='rise3':
  u=ti-ad if ti>ad else 0;return(1,1-exp(-u/15))
 if o=='rise4':
  u=ti-ad if ti>ad else 0;return(1,min(u,25),max(0,u-25))
 if o=='rise4a':
  u=ti-ad if ti>ad else 0;return(1,min(u,25))
 if o=='rise4b':
  u=ti-ad if ti>ad else 0;return(1,max(0,u-25))
 if ti<ad:up=0;
 elif wr>0 and ti<ad+wr:up=(ti-ad)/wr;
 elif ti<an:up=1;
 else:up=0;
 return(1,up,1 if ti>=an else 0)
def hf(t,y,o,l,ad,an,wr):
 b0=l[0]
 if o=='const':
  return[yi-b0 for yi in y]
 b1=l[1]
 if o=='step':
  if wr<=0:
   return[yi-b0-(b1 if ti>=ad else 0)for ti,yi in zip(t,y)]
  bc=[]
  for ti,yi in zip(t,y):
   if ti<ad:bc.append(yi-b0);
   elif ti>=ad+wr:bc.append(yi-b0-b1);
   else:bc.append(yi-b0-b1*(ti-ad)/wr);
  return bc
 if o=='stepov':
  b2=l[2];bc=[]
  for ti,yi in zip(t,y):
   if ti<ad:bc.append(yi-b0);
   else:
    r=1 if wr<=0 or ti>=ad+wr else(ti-ad)/wr;bc.append(yi-b0-b1*r-b2*exp(-(ti-ad)/2))
  return bc
 if o=='rise1':
  return[yi-b0-b1*(ti-ad if ti>ad else 0)for ti,yi in zip(t,y)]
 if o=='kink1':
  b2=l[2];bc=[]
  for ti,yi in zip(t,y):
   u=ti-ad;bc.append(yi-b0-(b1*u if u<0 else b2*u))
  return bc
 if o=='kink2':
  b2,b3=(l[2],l[3]);bc=[]
  for ti,yi in zip(t,y):
   u=ti-ad;bc.append(yi-b0-(b1*u if u<0 else b2*u+b3*u*u))
  return bc
 if o=='rise2':
  b2=l[2];bc=[]
  for ti,yi in zip(t,y):
   u=ti-ad if ti>ad else 0;bc.append(yi-b0-b1*u-b2*u*u)
  return bc
 if o=='rise2a':
  bc=[]
  for ti,yi in zip(t,y):
   u=ti-ad if ti>ad else 0;bc.append(yi-b0-b1*u*u)
  return bc
 if o=='rise3':
  bc=[]
  for ti,yi in zip(t,y):
   u=ti-ad if ti>ad else 0;bc.append(yi-b0-b1*(1-exp(-u/15)))
  return bc
 if o=='rise4':
  b2=l[2];bc=[]
  for ti,yi in zip(t,y):
   u=ti-ad if ti>ad else 0;bc.append(yi-b0-b1*(u if u<25 else 25)-b2*(u-25 if u>25 else 0))
  return bc
 if o=='rise4a':
  bc=[]
  for ti,yi in zip(t,y):
   u=ti-ad if ti>ad else 0;bc.append(yi-b0-b1*(u if u<25 else 25))
  return bc
 if o=='rise4b':
  bc=[]
  for ti,yi in zip(t,y):
   u=ti-ad if ti>ad else 0;bc.append(yi-b0-b1*(u-25 if u>25 else 0))
  return bc
 b2=l[2];bc=[]
 for ti,yi in zip(t,y):
  if ti<ad:bc.append(yi-b0);
  elif wr>0 and ti<ad+wr:bc.append(yi-b0-b1*(ti-ad)/wr);
  elif ti<an:bc.append(yi-b0-b1);
  else:bc.append(yi-b0-b2);
 return bc
def bf(t,y,w,o,l,ad,an,wr,aa):
 c=4*aa;jt=c*c/6;fc=0
 for r,wi in zip(hf(t,y,o,l,ad,an,wr),w):
  if-c<r<c:u=r/c;fc+=wi*jt*(1-(1-u*u)**3);
  else:fc+=wi*jt;
 return fc/(aa*aa)
def cd(t,y,w,o,ad,an,wr,aa,dk=4):
 m=len(t)
 if m==0:return(None,float('inf'),float('inf'));
 hk=[mk(o,ad,an,wr,t[i])for i in range(m)];p=len(hk[0]);k=1.5*aa;ct=4*aa;cw=list(w);l=None
 for it in range(dk):
  A=[[0]*p for _ in range(p)];b=[0]*p
  for i in range(m):
   ph=hk[i];ci=cw[i];yi=y[i]
   for a in range(p):
    pa=ph[a]
    if pa==0:continue;
    b[a]+=ci*pa*yi;ma=A[a]
    for c in range(p):ma[c]+=ci*pa*ph[c];
  nb=bd(A,b)
  if nb is None:
   if l is None:return(None,float('inf'),float('inf'));
   break
  l=nb
  for i in range(m):
   ph=hk[i];gu=0
   for j in range(p):gu+=l[j]*ph[j];
   r=abs(y[i]-gu)
   if it<2:
    cw[i]=w[i]*(1 if r<=k else k/r)
   elif r<ct:u=r/ct;cw[i]=w[i]*(1-u*u)*(1-u*u);
   else:cw[i]=0;
 rs=[]
 for i in range(m):
  ph=hk[i];gu=0
  for j in range(p):gu+=l[j]*ph[j];
  rs.append(y[i]-gu)
 kk=1.5*aa;cc=4*aa;jt=cc*cc/6;ht=0;tt=0
 for r,wi in zip(rs,w):
  a=r if r>=0 else-r;ht+=wi*(.5*r*r if a<=kk else kk*a-.5*kk*kk)
  if-cc<r<cc:u=r/cc;tt+=wi*jt*(1-(1-u*u)**3);
  else:tt+=wi*jt;
 s2=aa*aa;return(l,ht/s2,tt/s2)
def du(o,l,U):
 if o in('rise1','rise2a','rise3','rise4a','rise4b'):return l[1]>=0;
 if o=='rise2':return l[1]>=0 and l[1]+2*l[2]*U>=0;
 if o=='rise4':return l[1]>=0 and l[2]>=0;
 if o=='kink1':return l[2]>=0;
 if o=='kink2':return l[2]>=0 and l[2]+2*l[3]*U>=0;
 return True
def ce(t,y,w,o,ad,an,wr,aa,dk=4):
 U=t[-1]-ad if t else 0;l,bj,dz=cd(t,y,w,o,ad,an,wr,aa,dk)
 if l is None:return(None,float('inf'),o,float('inf'));
 if du(o,l,U):return(l,bj,o,dz);
 ae=[]
 if o=='rise2':ae=['rise2a','rise1'];
 elif o=='rise4':ae=['rise4a','rise4b'];
 elif o=='kink2':ae=['kink1'];
 ao=None
 for ck in ae:
  b2,c2,mu=cd(t,y,w,ck,ad,an,wr,aa,dk)
  if b2 is not None and du(ck,b2,U):
   if ao is None or mu<ao[0]:ao=(mu,b2,c2,ck);
 if ao is not None:return(ao[1],ao[2],ao[3],ao[0]);
 b0,c0,nl=cd(t,y,w,'const',ad,an,wr,aa,dk);return(b0,c0,'const',nl)
def bg(o,l,U):
 if o=='rise1':return l[1]*U;
 if o=='rise2':return l[1]*U+l[2]*U*U;
 if o=='rise2a':return l[1]*U*U;
 if o=='rise3':return l[1]*(1-exp(-U/15));
 if o=='rise4':return l[1]*min(U,25)+l[2]*max(0,U-25);
 if o=='rise4a':return l[1]*min(U,25);
 if o=='rise4b':return l[1]*max(0,U-25);
 if o=='kink1':return l[2]*U;
 if o=='kink2':return l[2]*U+l[3]*U*U;
 return 0
def ge(o,l,U):
 if o=='const':return False;
 return bg(o,l,U)>0 if o.startswith('rise')or o.startswith('kink')else l[1]>0
def dg(t,y,w,o,aq,aa,wr=0):
 pf=ee(t,y,w);aj=[]
 for ad in aq:
  A,b=av(pf,o,ad,None,wr);l=bd(A,b)
  if l is None:continue;
  aj.append((bf(t,y,w,o,l,ad,None,wr,aa),ad,l))
 if not aj:return;
 aj.sort(key=lambda s:s[0]);dv=[s for s in aj if ge(o,s[2],t[-1]-s[1])];iw=dv if dv else aj;ch=[]
 for _,ad,_b in iw:
  if all((abs(ad-r)>6 for r in ch)):ch.append(ad);
  if len(ch)>=4:break;
 hl=[];eh=set()
 for ad in ch:
  i=aq.index(ad)
  for j in range(max(0,i-1),min(len(aq),i+2)):
   if aq[j]not in eh:eh.add(aq[j]);hl.append(aq[j]);
 ao=None
 for ad in hl:
  l,bj,ek,dz=ce(t,y,w,o,ad,None,wr,aa,dk=2)
  if l is None:continue;
  if ek=='rise4b':ek,ad=('rise1',ad+25);
  up=ge(ek,l,t[-1]-ad);mr=(0 if up else 1,dz)
  if ao is None or mr<ao[0]:ao=(mr,bj,ad,l,ek);
 if ao is None:return;
 return(ao[1],ao[2],ao[3],ao[4],ch)
def fb(ta,ad):
 i=bl(ta,ad)
 if i<6 or len(ta)-i<7:return False;
 if ta[i-1]-ta[0]<10:return False;
 if ta[-1]-ta[i]<14:return False;
 return True
def ab(t,y,w,a,b):
 ys=[];ws=[]
 for i in range(len(t)):
  if a<=t[i]<b:ys.append(y[i]);ws.append(w[i]);
 if not ys:return(None,0,0);
 return(he(ys,ws),sum(ws),len(ys))
def ak(t,y,w,a,b):
 m,sw,nn=ab(t,y,w,a,b)
 if nn>=3 or not t:return(m,sw,nn);
 lo,hi=(a,b)
 for _ in range(6):
  ms=max(hi-lo,1);lo-=.5*ms;hi+=.5*ms;m,sw,nn=ab(t,y,w,max(lo,t[0]),min(hi,t[-1]+1))
  if nn>=3:break;
 return(m,sw,nn)
def bh(t,y,w,a,b,ju):
 fc=0;di=0
 for i in range(len(t)):
  if a<=t[i]<b:
   fc+=w[i]
   if y[i]>ju:di+=w[i];
 return di/fc if fc>0 else 0
def bp(aj,gj):
 if not aj:return gj;
 dl=min((s[0]for s in aj));hm=sorted(aj,key=lambda s:s[1]);ix=min(range(len(hm)),key=lambda i:hm[i][0]);gk=ix
 while gk>0 and hm[gk-1][0]<=dl+bv:gk-=1;
 gm=ix
 while gm<len(hm)-1 and hm[gm+1][0]<=dl+bv:gm+=1;
 kx=0;jn=0
 for c,ad in hm[gk:gm+1]:mt=exp(-(c-dl)/dt);kx+=mt*ad;jn+=mt;
 if jn<=0:return min(aj)[1];
 jv=kx/jn;gn=hm[gm][1]-hm[gk][1];jw=dh if gn<=10 else 0;return jv+jw*(hm[ix][1]-jv)
def cf(t,y,w,ap,ae,an,aa,dw=False):
 pf=ee(t,y,w);aj=[];ar={}
 for tc in ae:
  ao=None
  for kd,w2 in ap:
   kh=max(an,tc+.5)if kd=='spike' and an is not None else an;A,b=av(pf,kd,tc,kh,w2);l=bd(A,b)
   if l is None:continue;
   c=bf(t,y,w,kd,l,tc,kh,w2,aa)
   if kd.startswith('kink'):ha=l[1]*max(0,tc-t[0]);c+=min(25,2.5*(ha/(3*aa))**2);
   if dw and((kd,w2)not in ar or c<ar[kd,w2]):ar[kd,w2]=c;
   if ao is None or c<ao[0]:ao=(c,tc);
  if ao is not None:aj.append(ao);
 if dw:return(aj,ar);
 return aj
def et(t,y,w,ap,ae,an,aa,dk=2,hx=None):
 if len(ae)>18:
  lt=cf(t,y,w,ap,ae,an,aa)
  if lt:
   mb,il=min(lt);lv=set((c for c,tc in lt if c<=mb+3));ff=[c for c in ae if abs(c-il)<=12 or c in lv or(hx is not None and abs(c-hx)<=10)]
   if len(ff)<9:ff=sorted(ae,key=lambda c:abs(c-il))[:9];
   if len(ff)>20:
    st=len(ff)/20;ff=[ff[int(i*st)]for i in range(20)]
   ae=ff
 aj=[]
 for tc in ae:
  t2=an;ao=None
  for kd,w2 in ap:
   if kd=='spike' and t2 is not None:kh=max(t2,tc+.5);
   else:kh=t2;
   l,ii,ek,hq=ce(t,y,w,kd,tc,kh,w2,aa,dk)
   if l is None:continue;
   sc=hq
   if ek.startswith('kink'):ha=l[1]*max(0,tc-t[0]);sc+=min(25,2.5*(ha/(3*aa))**2);
   jd=tc+25 if ek=='rise4b' else tc
   if ao is None or sc<ao[0]:ao=(sc,jd);
  if ao is not None:aj.append(ao);
 return aj
def ef(tf,yf,o,fy,an,wr,aa,at,ay,aw,aq=None):
 if o.startswith('rise')or o.startswith('kink'):
  ap=[(kd,0)for kd in('rise1','rise2','rise3','rise4','kink1','kink2')]
 elif o in('step','stepov'):
  ap=[(kd,w)for kd in('step','stepov')for w in(0,1.5,4)]
 else:
  ap=[('spike',w)for w in(0,1.5,3)]
 go=fy;ei=aa;ae=list(aq)if aq else[x for x in at if fy-40<=x<=fy+20]
 if o=='spike' and an is not None:
  ae=[x for x in ae if x<an-.5]
 if ae:
  gv=et(at,ay,aw,ap,ae,an,ei,dk=2,hx=fy);go=bp(gv,fy)
  if len(ap)>3:
   on,ar=cf(at,ay,aw,ap,ae,an,ei,dw=True);nw=sorted(ar,key=lambda k:ar[k])[:3];ap=[c for c in ap if c in nw]or ap
 lo,hi=(go-45,go+25);wt,wy=(list(tf),list(yf))
 if len(wt)>600:
  lu=len(wt)/600;kf=[int(i*lu)for i in range(600)];wt=[wt[i]for i in kf];wy=[wy[i]for i in kf]
 ww=[1]*len(wt);ae=[]
 for i,ti in enumerate(wt):
  if lo<=ti<=hi:
   ae.append(ti)
   if i+1<len(wt)and wt[i+1]<=hi:ae.append(.5*(ti+wt[i+1]));
 if not ae:return go;
 if len(ae)>48:
  st=len(ae)/48;ae=[ae[int(i*st)]for i in range(48)]
 return bp(et(wt,wy,ww,ap,ae,an,ei,dk=3,hx=fy),go)
def bi(o,l,ad,an,wr,tt):
 ph=mk(o,ad,an,wr,tt);return sum((l[j]*ph[j]for j in range(len(l))))
def iu(ta,tn,yn,aa):
 if len(tn)<9:return;
 c0=af(yn[:-6])if len(yn)>12 else af(yn);kz=c0+max(.16,2.6*aa);iy=c0+max(.08,1.3*aa)
 for k in(2,3,4,5):
  if len(tn)<k+3:continue;
  ew=yn[-k:]
  if af(ew)<=kz:continue;
  if sum((1 for v in ew if v>iy))<k-1:continue;
  if sum((1 for v in ew if v>kz))<2:continue;
  cn=yn[-k-3:-k]if len(yn)>=k+3 else yn[:-k]
  if cn and af(cn)>kz+.25*aa:continue;
  ah=tn[-k];kg=k
  while kg<6 and len(tn)>kg and(yn[-kg-1]>kz):kg+=1;ah=tn[-kg];
  le=None
  for x in ta:
   if x<ah:le=x;
   else:break;
  if le is None:continue;
  ho=sum((1 for x in ta if x>=ah));hp=ta[-1]-.5*(le+ah)<7 or(ho<=6 and ta[-1]-ah<14)
  if not hp:continue;
  dm=af(ew);gw=False;cs=tn[:-k];ea=yn[:-k]
  for i in range(len(cs)):
   if ea[i]<dm-.1:continue;
   j=br(cs,cs[i]+10);ff=ea[i:j]
   if len(ff)>=3 and af(ff)>=dm-.1:gw=True;break;
  if gw:continue;
  bz=ah-le
  if bz>=3 and ew[0]>=max(ew)-1e-09 and(ew[-1]<c0+.55*(ew[0]-c0)):continue;
  return ah
 return
def solve(t,v):
 dc,al,cj,tf,yf,ga,ta,ya,gl,gx=cy(t,v)
 if cj is None or gx<=0 or len(ta)>2500:return(dc,al);
 o,tc,t2,wr,l=cj;jx=[];fl=0
 for j in range(len(tf)):
  nm=yf[j]-(gx if ga[j]else 0);gy=nm-bi(o,l,tc,t2,wr,tf[j])<-.5*gx;jx.append(gy)
  if gy!=ga[j]:fl+=1;
 if fl<2:return(dc,al);
 fm=list(ya);jj=0
 for i in range(len(ta)):
  if not gl[i]:
   if jx[jj]:fm[i]=ya[i]+gx;
   jj+=1
 ja,jb,no,np,nq,ok,nr,ns,nt,ol=cy(t,v,fm,gx);return(ja,jb)
def cy(t,v,dx=None,hn=0):
 n=len(t);y=[log(max(vi,1e-12))for vi in v];am=er(t,y);ta=[t[i]for i in range(n)if am[i]];ya=[y[i]for i in range(n)if am[i]]
 if len(ta)<15:return('insufficient_data',None,None,[],[],[],ta,ya,[],0);
 if ta[-1]-ta[0]<14:return('insufficient_data',None,None,[],[],[],ta,ya,[],0);
 if dx is None:el,ex=ed(ta,ya);
 else:el,ex=(dx,hn);
 gl=dr(ta,el);tf=[ta[i]for i in range(len(ta))if not gl[i]];yf=[el[i]for i in range(len(ta))if not gl[i]]
 if len(tf)<10:return('insufficient_data',None,None,tf,yf,[],ta,ya,gl,ex);
 at,ay,aw=de(tf,yf);ay,yf=ds(at,ay,tf,yf);fz=[yf[i+1]-yf[i]for i in range(len(yf)-1)];db=[yf[i+1]-yf[i]for i in range(len(yf)-1)if tf[i+1]-tf[i]<=3];hy=db if len(db)>=8 else fz;md=af(hy);aa=max(.02,1.15*1.4826*af([abs(d-md)for d in hy])/sqrt(2));nu,cu,om=cd(at,ay,aw,'const',at[0],None,0,aa);cl=iu(ta,tf,yf,aa);cm=[x for x in at if fb(ta,x)];ej=72 if len(at)>250 else 100
 if len(cm)>ej:
  st=len(cm)/ej;aq=[cm[int(i*st)]for i in range(ej)]
 else:aq=cm;
 dc,al=('no_change',None);au=None
 if aq:
  ac=None;co=[]
  for ic,nx in(('step',(0,1.5,4)),('stepov',(0,2.5))):
   for wr in nx:
    r=dg(at,ay,aw,ic,aq,aa,wr=wr)
    if r and(ac is None or r[0]<ac[0]):ac=(r[0],r[1],r[2],wr,ic);co=r[4];
  z=None
  for o in('rise1','rise2','rise3','rise4'):
   r=dg(at,ay,aw,o,aq,aa)
   if r and(z is None or r[0]<z[0]):z=(r[0],r[1],r[2],r[3]);
  jc=None
  if ac is not None:
   ey=[];eh=set()
   for mv in co:
    i1=aq.index(mv)if mv in aq else 0
    for j in range(max(0,i1-1),min(len(aq),i1+2)):
     if aq[j]not in eh:eh.add(aq[j]);ey.append(aq[j]);
   je=[]
   for ad in aq:
    ez,mg,lh=ab(at,ay,aw,ad-25,ad);dp,na,li=ab(at,ay,aw,ad,ad+12)
    if ez is None or dp is None or lh<3 or(li<3):continue;
    je.append((dp-ez,ad))
   je.sort(key=lambda s:-s[0]);fp=[]
   for e,ad in je:
    if e<max(.1,2.2*aa):break;
    if all((abs(ad-p)>6 for p in fp)):fp.append(ad);
    if len(fp)>=8:break;
   for ad in fp:
    i1=aq.index(ad)
    for j in range(max(0,i1-1),min(len(aq),i1+2)):
     if aq[j]not in eh:eh.add(aq[j]);ey.append(aq[j]);
   sm=[af(ay[max(0,i-1):i+2])for i in range(len(ay))];fq=af(sm);ie=fq+.35*(bo(sm,.9)-fq);dd=[];fg=None
   for i in range(1,len(at)):
    if sm[i-1]<=ie<sm[i]:
     fg=at[i]
     if fg not in eh:eh.add(fg);ey.append(fg);
    elif sm[i-1]>ie>=sm[i]and fg is not None:dd.append((fg,at[i]));fg=None;
   dn=[x for x in at if min(ey)+1<x<=at[-1]-.5]
   if len(dn)>36:
    st=len(dn)/36;dn=[dn[int(i*st)]for i in range(36)]
   jf=[]
   for ad in aq:
    ez,mg,lh=ab(at,ay,aw,ad-12,ad);dp,na,li=ab(at,ay,aw,ad,ad+25)
    if ez is None or dp is None or lh<3 or(li<3):continue;
    jf.append((ez-dp,ad))
   jf.sort(key=lambda s:-s[0]);em=[]
   for e,ad in jf:
    if e<max(.1,2.2*aa):break;
    if all((abs(ad-p)>6 for p in em)):em.append(ad);
    if len(em)>=6:break;
   dn=sorted(set(dn)|set(em));ki=ee(at,ay,aw);jg=[]
   for tc in ey:
    for t2 in dn:
     if t2<=tc+.5:continue;
     A,b=av(ki,'spike',tc,t2,0);l=bd(A,b)
     if l is None or l[1]<=.05:continue;
     jg.append((bf(at,ay,aw,'spike',l,tc,t2,0,aa),tc,t2))
   jg.sort();ai=[]
   for _c,tc,t2 in jg:
    if all((abs(tc-p[0])>3 or abs(t2-p[1])>3 for p in ai)):ai.append((tc,t2));
    if len(ai)>=12:break;
   for cp in dd:
    if all((abs(cp[0]-p[0])>3 or abs(cp[1]-p[1])>3 for p in ai)):ai.append(cp);
    if len(ai)>=16:break;
   fh=[];ig=[]
   for tc,t2 in ai:
    for wr in(0,2):
     l,bj,nc,dz=ce(at,ay,aw,'spike',tc,t2,wr,aa,dk=3)
     if l is None:continue;
     ig.append((dz,bj,tc,l,t2,wr))
     if l[1]>.08 and l[2]<.65*l[1]:fh.append((dz,bj,tc,l,t2,wr));
   iw=fh if fh else ig;ba=[]
   for kj in sorted(iw):
    mh,bj,tc,l,t2,wr=kj
    if all((abs(tc-c[1])>3 or abs(t2-c[3])>3 for c in ba)):ba.append((bj,tc,l,t2,wr));
    if len(ba)>=3:break;
   for hl in ba:
    bj,tc,l,t2,wr=hl;ax=[x for x in at if tc+1<=x<=at[-1]-.5]
    if len(ax)>28:
     st=len(ax)/28;ax=[ax[int(i*st)]for i in range(28)]
    ji=[];nz=ee(at,ay,aw)
    for jp in ax:
     A,b=av(nz,'spike',tc,jp,0);ft=bd(A,b)
     if ft is not None:ji.append((bf(at,ay,aw,'spike',ft,tc,jp,0,aa),jp));
    if ji:
     ob=min(ji)[1];hd=[x for x in ax if abs(x-ob)<=12]or ax
     if len(hd)>8:
      st=len(hd)/8;hd=[hd[int(i*st)]for i in range(8)]
     ax=hd
    en=[]
    for jp in ax:
     ft,ii,nc,mj=ce(at,ay,aw,'spike',tc,jp,wr,aa,dk=2)
     if ft is not None:en.append((mj,jp));
    if en:t2=bp(en,t2);
    l,bj,nc,oc=ce(at,ay,aw,'spike',tc,t2,wr,aa,dk=3)
    if l is None:continue;
    ag,mg,mi=ab(at,ay,aw,max(at[0],tc-45),tc);cv,op,od=ab(at,ay,aw,tc,t2);kq=t2+.6*(at[-1]-t2);df,oe,of=ak(at,ay,aw,kq,at[-1]+1)
    if ag is None or cv is None or df is None:continue;
    bb=cv-ag;se=1.25*aa*sqrt(1/max(mi,1)+1/max(od,1));im=[ay[i]for i in range(len(at))if tc<=at[i]<t2];jk=bo(im,.75)if im else cv;fr=jk-ag;eb=(df-ag)/fr if fr>0 else 1;az=[tf[i]for i in range(len(tf))if tc<=tf[i]<t2 and yf[i]>ag+.35*bb];hr=sum((1 for i in range(len(tf))if tf[i]>=t2));fe=bh(at,ay,aw,tc,t2,ag+.4*bb);hb=[ay[i]for i in range(len(at))if max(at[0],tc-35)<=at[i]<tc];hs=bo(hb,.75)if len(hb)>=5 else ag;io=(t2-tc)/3;fu,oq,mw=ak(at,ay,aw,tc,tc+io);fj,ot,oa=ak(at,ay,aw,t2-io,t2);ir,ou,og=ak(at,ay,aw,tc+2,tc+7);eo=[(tf[i],yf[i])for i in range(len(tf))if tc<=tf[i]<t2];jl=max(eo,key=lambda p:p[1])[0]if eo else tc;jm=max((p[1]for p in eo),default=ag);gb=fu is not None and fj is not None and(ir is not None)and(fu-fj>=.5*bb)and(jm>=ag+.7*bb)and(jl<=tc+.3*(t2-tc))and(fj<ag+.5*bb)and(ir<ag+.4*bb);hu=len(az)>=3 and az[-1]-az[0]>=1 or(len(az)>=2 and az[-1]-az[0]>=1.5)or(len(az)>=2 and fe>=.9 and(bb>=.3));fi=bb;kr=bh(at,ay,aw,max(at[0],tc-90),tc,ag+.5*bb)
    if cu-bj>=13 and fi>=max(.16,3*se)and(kr<=.4)and(l[1]>.1)and(eb<=.5 or(eb<=.58 and cv-df>=.3*bb))and(cv-df>=.35*bb)and(cv>=hs+max(.03,.12*bb))and(1<=t2-tc<=120)and hu and(hr>=2)and(fe>=.5)and(not gb)and(ac is None or bj<=ac[0]+10):au=('spike_recovery','spike',tc,t2,wr,l,bj);break;
  def dy(bb,ad):
   oo,ks,mw=ab(at,ay,aw,at[0]-1,ad);no,ip,oa=ab(at,ay,aw,ad,at[-1]+1)
   if ks<=0 or ip<=0:return False;
   se=1.4*aa*sqrt(1/ks+1/ip);return bb>=max(.13,3.5*se)
  gz=15
  if au is None:
   bu=False;bk=False
   if ac is not None:
    bj,tc,l,wr,ov=ac;ag,mg,lh=ab(at,ay,aw,at[0]-1,tc);bs,na,li=ab(at,ay,aw,tc+wr,at[-1]+1)
    if cu-bj>=gz and l[1]>0 and dy(l[1],tc)and(ag is not None)and(bs is not None)and(bs-ag>=.5*l[1])and(bh(at,ay,aw,tc+wr,at[-1]+1,l[0]+.5*l[1])>=.55):bu=True;
   if z is not None:
    bj,tc,l,o=z;U=at[-1]-tc;fc=bg(o,l,U);iq=at[-1]-max(3,U/3);fv,ow,ox=ab(at,ay,aw,iq,at[-1]+1)
    if cu-bj>=gz and fc>0 and dy(fc,tc)and(bh(at,ay,aw,iq,at[-1]+1,l[0]+.5*fc)>=.5 or(fv is not None and fv>=l[0]+.5*fc)):bk=True;
   if bu or bk:
    def jh(ep,fw):
     cx=at[-1]-ep;m1,w1,mw=ak(at,ay,aw,ep+fw*cx,ep+(fw+.3)*cx);m3,w3,og=ak(at,ay,aw,at[-1]-cx/3,at[-1]+1)
     if m1 is None or m3 is None:return(0,1);
     se=1.4*aa*sqrt(1/max(w1,1e-09)+1/max(w3,1e-09));return(m3-m1,se)
    fx,kv=jh(ac[1]+ac[3],0)if bu else(0,1);gc=ac[2][1]if bu else 0;fs=bg(z[3],z[2],at[-1]-z[1])if bk else 0;ca=0
    if bk:
     def mc(o,l,ad):oh=at[-1]-ad;return bi(o,l,ad,None,0,at[-1])-bi(o,l,ad,None,0,ad+.6*oh);
     ca=mc(z[3],z[2],z[1]);b2,c2,oi,lf=ce(at,ay,aw,'rise2',z[1],None,0,aa,dk=3)
     if b2 is not None and c2<=z[0]+6:ca=max(ca,mc(oi,b2,z[1]));
     b1,c1,oj,oy=ce(at,ay,aw,'rise1',z[1],None,0,aa,dk=3)
     if b1 is not None and c1<=z[0]+8:ca=max(ca,mc(oj,b1,z[1]));
    kt=fx>=max(.07,2.2*kv,.15*gc);ku=ca>=.05*fs;be=False
    if bk and bu:
     if z[0]<=ac[0]-3 and ku:be=True;
     elif ac[0]<=z[0]-6:be=False;
     elif ca>=.16*fs and fx>=max(.05,1.5*kv):be=True;
    elif bk:be=True;
    if be:au=('sustained_rise',z[3],z[1],None,0,z[2],z[0]);
    elif bu:au=('step_stable',ac[4],ac[1],None,ac[3],ac[2],ac[0]);
    elif bk:au=('sustained_rise',z[3],z[1],None,0,z[2],z[0]);
  if au is not None:
   me,o,tc,t2,wr,l,bj=au
   if me=='step_stable':
    hc=[x for x in ta if x<tc];bz=tc-hc[-1]if hc else 0
    if bz>=3:
     ff=[(tf[i],yf[i])for i in range(len(tf))if tc<=tf[i]<=tc+5]
     if len(ff)>=3:
      eq=ff[0][1];kw=[p[1]for p in ff[1:]];fa=[yf[i]for i in range(len(tf))if tf[i]<tc];ag=af(fa[-12:])if fa else l[0]
      if eq>=max((p[1]for p in ff))-1e-09 and af(kw)<eq-.4*max(.05,eq-ag):
       bs,_w,_n=ab(at,ay,aw,tc+6,at[-1]+1)
       if bs is None or bs-l[0]<max(.13,3.5*aa):au=None;
   if au is not None:al=ef(tf,yf,o,tc,t2,wr,aa,at,ay,aw,aq);al=min(max(al,t[0]),t[-1]);dc=me;
 cj=None
 if au is not None:
  ny,ih,lw,lf,lx,kl,ii=au;km,ly,kn,lz=ce(at,ay,aw,ih,al if al is not None else lw,lf,lx,aa,dk=3)
  if km is not None:
   cj=(kn,al if al is not None else lw,lf,lx,km)
  else:cj=(ih,lw,lf,lx,kl);
 else:cj=('const',at[0],None,0,nu);
 ga=[el[i]!=ya[i]for i in range(len(ta))if not gl[i]]
 if cl is not None:
  bq=False
  if au is not None and al is not None and(al<cl-5):
   me,o,tc,t2,wr,l,bj=au;mz,ly,mf,lz=ce(at,ay,aw,o,al,t2,wr,aa,dk=3)
   if mz is not None:l,o,tc=(mz,mf,al);
   lg=l[1]if o in('step','spike','stepov')else bg(o,l,at[-1]-tc);ij=al+.5*(cl-al);ec,_w,_n=ab(at,ay,aw,al,ij);do,_w,_n=ab(at,ay,aw,ij,cl);ko=bi(o,l,tc,t2,wr,cl)-l[0]
   if ec is not None and do is not None and(lg>0)and(ec>=l[0]+.12*lg)and(do>=l[0]+.28*lg)and(ko>=.18*lg):bq=True;
  if not bq:return('insufficient_data',None,cj,tf,yf,ga,ta,ya,gl,ex);
 if dc=='no_change':return('no_change',None,cj,tf,yf,ga,ta,ya,gl,ex);
 return(dc,al,cj,tf,yf,ga,ta,ya,gl,ex)
def main():
 hz=os.environ.get('MAKEFUN_INPUT_DIR','/input');gp=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 try:jy=sorted(os.listdir(hz));
 except OSError:return;
 os.makedirs(gp,exist_ok=True)
 for iz in jy:
  if not iz.endswith('.in'):continue;
  with open(os.path.join(hz,iz),'r',encoding='utf-8')as f:kp=json.load(f);
  t=[float(x)for x in kp['timestamps']];v=[float(x)for x in kp['values']];dc,al=solve(t,v);bc={'label':dc,'onset_time':round(al,4)if al is not None else None}
  with open(os.path.join(gp,iz[:-3]+'.out'),'w',encoding='utf-8')as f:f.write(json.dumps(bc)+'\n');
if __name__=='__main__':main();
