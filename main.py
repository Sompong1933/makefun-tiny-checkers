import json,os,urllib.request as u
A=[0,0,2,4,7,11,16,0];M=[];K=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);M.append(A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(r==0 and(8 if f in(2,6) else 4 if f==4 else 0)));K.append(3*(min(f,7-f)+min(r,7-r))-6)
C=[15<<28,15];TT={};Y={};HH={};N=[0];F=[0];B=16000;V=100001
def _b(s,d,m):
 r=s>>2;f=(s&3)*2+(r&1);r+=(1 if d<2 else-1)*m;f+=(-1 if d%2==0 else 1)*m;return r*4+(f>>1)if 0<=r<8 and 0<=f<8 else-1
D=tuple(_b(s,d,1)for s in range(32)for d in range(4));Q=tuple(_b(s,d,2)for s in range(32)for d in range(4))
def L(m):return(m&-m).bit_length()-1
def G(b,w,k,s):
 q=b if s==0 else w;t=w if s==0 else b;o=b|w;c=C[s];v=[];W=lambda g:(2*(s and not g),2+2*(g or s))
 def J(a,x,g,o,t,p):
  j=0
  for d in range(*W(g)):
   l=Q[x*4+d]
   if l<0 or o>>l&1:continue
   z=D[x*4+d]
   if not t>>z&1:continue
   j=1;e=p|1<<z
   if not g and c>>l&1:v.append(a|l<<5|e<<10|1<<42)
   else:J(a,l,g,o&~(1<<z),t&~(1<<z),e)
  if not j and p:v.append(a|x<<5|p<<10)
 m=q
 while m:
  x=L(m);m&=m-1;g=k>>x&1;J(x,x,g,o&~(1<<x),t,0)
 if v:return v
 m=q
 while m:
  x=L(m);m&=m-1;g=k>>x&1
  for d in range(*W(g)):
   y=D[x*4+d]
   if y>=0 and not o>>y&1:v.append(x|y<<5|(1<<42 if not g and c>>y&1 else 0))
 return v
def X(b,w,k,s,m,q):
 f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
 if s==0:b=b^1<<f|1<<t;w&=~c
 else:w=w^1<<f|1<<t;b&=~c
 z=k&~c
 if k>>f&1:z^=1<<f|1<<t
 elif m>>42&1:z|=1<<t
 return b,w,z,s^1,0 if c else q+1
def E(b,w,k,s):
 a=0;p=0
 for m,g in((b,1),(w,-1)):
  while m:
   q=L(m);m&=m-1;z=q if g>0 else 31-q
   if k>>q&1:a+=g*300;p+=g*K[z]
   else:a+=g*100;p+=g*M[z]
 r=a+p+a*(24-(b|w).bit_count())//96
 return r if s==0 else-r
def S(b,w,k,s,q,d,a,be,p):
 N[0]+=1
 if F[0]or N[0]>=B:F[0]=1;return 0
 if q>=40:return 0
 v=G(b,w,k,s)
 if not v:return-100000+p
 if d<=0 and not v[0]>>10:return E(b,w,k,s)
 z=b|w<<32|k<<64|s<<96|q<<97;e=TT.get(z);t=-1
 if e:
  if e[0]>=d:
   r=e[2]
   if r>99900:r-=p
   elif r<-99900:r+=p
   if e[1]==1 or e[1]==2 and r>=be or e[1]==3 and r<=a:return r
  t=e[3]
 o=[]
 for m in v:
  c=m>>10&0xFFFFFFFF;x=0
  if m==t:x=6000000
  elif c:
   y=0;g=c
   while g:
    j=L(g);g&=g-1;y+=3 if k>>j&1 else 1
   x=5000000+y*16+(m>>42&1)*8
  elif m>>42&1:x=4000000
  else:
   f=m&31;g=m>>5&31
   if Y.get((p,0))==m:x=3000001
   elif Y.get((p,1))==m:x=3000000
   else:x=HH.get((s,f,g),0)
  o.append((-x,m))
 o.sort();A=a;bs=-V;bm=o[0][1]
 for _,m in o:
  nb,nw,nk,ns,nq=X(b,w,k,s,m,q);r=-S(nb,nw,nk,ns,nq,d-1,-be,-A,p+1)
  if F[0]:return 0
  if r>bs:bs=r;bm=m
  if r>A:
   A=r
   if A>=be:
    if not m>>10&0xFFFFFFFF:
     f=m&31;g=m>>5&31
     if Y.get((p,0))!=m:Y[(p,1)]=Y.get((p,0),-1);Y[(p,0)]=m
     HH[(s,f,g)]=HH.get((s,f,g),0)+d*d
    break
 r=bs
 if r>99900:r+=p
 elif r<-99900:r-=p
 TT[z]=(d,3 if bs<=a else 2 if bs>=be else 1,r,bm)
 return bs
def R(b,w,k,s,q,v):
 if len(v)==1:return v[0]
 z=v[0];N[0]=0;F[0]=0
 for d in range(1,13):
  if d>1 and N[0]>B*.7:break
  A=-V;be=V;cb=z;cs=-V
  for m in sorted(v,key=lambda m:m!=z):
   nb,nw,nk,ns,nq=X(b,w,k,s,m,q);r=-S(nb,nw,nk,ns,nq,d-1,-be,-A,1)
   if F[0]:break
   if r>cs:cs=r;cb=m
   if r>A:A=r
  if F[0]:break
  z=cb
 return z
SN=lambda i:"abcdefgh"[(i&3)*2+((i>>2)&1)]+str(i//4+1)
def O(t):
 x,s,q=t.split();b=sum(1<<i for i,c in enumerate(x)if c in'bB');w=sum(1<<i for i,c in enumerate(x)if c in'wW');k=sum(1<<i for i,c in enumerate(x)if c.isupper())
 return b,w,k,0 if s=='b' else 1,int(q)
def T(m,o):
 f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
 if not c:return SN(f)+SN(t)
 h=[f];x=f;r=c;o&=~(1<<f)
 while r:
  for d in range(4):
   l=Q[x*4+d];z=D[x*4+d]
   if l>=0 and r>>z&1 and not o>>l&1:h.append(l);r&=~(1<<z);o&=~(1<<z);x=l;break
  else:break
 return''.join(SN(i)for i in h)
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,y):
 return json.load(u.urlopen(u.Request(U+p,json.dumps(y).encode(),{"content-type":"application/json"})))
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,q=O(g["position"]);d={T(m,b|w):m for m in G(b,w,k,s)};v=[d[t]for t in g["legal_moves"]]
  g=P("/move",{"game":g["game"],"move":T(R(b,w,k,s,q,v),b|w)})
