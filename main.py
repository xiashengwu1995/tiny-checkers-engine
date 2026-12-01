import json,os,urllib.request as R
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[-1]*128;J=[-1]*128
for q in range(32):
 r,f=q//4,q%4*2+q//4%2
 for d,(a,b) in enumerate(D):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   z=x*4+(y-x%2)//2;S[q*4+d]=z
   x,y=x+a,y+b
   if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y-x%2)//2
M=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
K=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
C=(4026531840,15);T={};N=[0];L=12000;I={}
class X(Exception):pass
def _j(q,g,o,t,a,p,z,s):
 d=range(4) if g else range(2) if s==0 else range(2,4);f=0
 for i in d:
  y=J[q*4+i]
  if y<0 or o>>y&1:continue
  h=S[q*4+i]
  if not t>>h&1 or a>>h&1:continue
  f=1;n=a|1<<h
  if not g and C[s]>>y&1:z.append((p+(y,),n,1))
  else:_j(y,g,(o&~(1<<h)&~(1<<q))|1<<y,t&~(1<<h),n,p+(y,),z,s)
 if not f and a:z.append((p,a,0))
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;c=[];m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;_j(q,k>>q&1,o,t,0,(q,),c,s)
 if c:return c
 v=[];m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;g=k>>q&1
  for d in range(4) if g else range(2) if s==0 else range(2,4):
   y=S[q*4+d]
   if y>=0 and not o>>y&1:v.append(((q,y),0,not g and C[s]>>y&1))
 return v
def P(b,w,k,s,v):
 p,a,c=v;q,e=p[0],p[-1];g=k>>q&1
 if s==0:b=b&~(1<<q)&~a|1<<e;w&=~a
 else:w=w&~(1<<q)&~a|1<<e;b&=~a
 k&=~(1<<q)&~a
 if g or c:k|=1<<e
 return b,w,k
def V(b,w,k,s):
 m=p=0;x=b
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y
  if k>>q&1:m+=130;p+=K[q]
  else:m+=100;p+=M[q]
 x=w
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y
  if k>>q&1:m-=130;p-=K[31-q]
  else:m-=100;p-=M[31-q]
 v=m+p+int(m*(24-(b|w).bit_count())/96)
 return v if s==0 else -v
def U(b,w,k,s,v):
 a=v[1];t=k&(w if s==0 else b);z=0
 while a:
  y=a&-a;q=y.bit_length()-1;a^=y;z+=130 if t>>q&1 else 100
 return z+30*v[2]
def Z(b,w,k,s,a,be,p,q):
 N[0]+=1
 if N[0]>L:raise X
 if q>=40:return 0
 t=V(b,w,k,s)
 if t>=be:return be
 a=max(a,t);v=G(b,w,k,s)
 if not v:return -100000+p
 c=sorted([x for x in v if x[1]],key=lambda x:-U(b,w,k,s,x))
 if not c:return t
 for y in c:
  d,e,f=P(b,w,k,s,y);z=-Z(d,e,f,1-s,-be,-a,p+1,0)
  if z>a:
   a=z
   if a>=be:break
 return a
def Y(b,w,k,s,d,a,be,p,q):
 N[0]+=1
 if N[0]>L:raise X
 if q>=40:return 0
 h=(b,w,k,s,q);e=T.get(h);m=None
 if e and e[0]>=d:
  _,f,v,m=e
  if f==0:return v
  if f==1 and v>a:a=v
  elif f==2 and v<be:be=v
  if a>=be:return v
 v=G(b,w,k,s)
 if not v:return -100000+p
 if d<=0:return Z(b,w,k,s,a,be,p,q)
 o=sorted(v,key=lambda x:-1000000 if x==m else -10000-U(b,w,k,s,x) if x[1] else -I.get((s,x[0][0],x[0][-1]),0))
 a0=a;z=-100000;y=None
 for x in o:
  d2,e2,f2=P(b,w,k,s,x);u=-Y(d2,e2,f2,1-s,d-1,-be,-a,p+1,0 if x[1] else q+1)
  if u>z:z=u;y=x
  if u>a:
   a=u
   if a>=be:
    if not x[1]:I[(s,x[0][0],x[0][-1])]=I.get((s,x[0][0],x[0][-1]),0)+d*d
    break
 if len(T)>200000:T.clear()
 T[h]=(d,2 if z<=a0 else 1 if z>=be else 0,z,y)
 return z
def W(t):
 p=t.split();s=p[0];b=w=k=0
 for i,c in enumerate(s):
  if c in 'bB':b|=1<<i
  elif c in 'wW':w|=1<<i
  if c in 'BW':k|=1<<i
 return b,w,k,p[1]!='b',int(p[2]) if len(p)>2 else 0
def E(q):return "abcdefgh"[q%4*2+q//4%2]+str(q//4+1)
def F(t,l):
 if len(l)==1:return l[0]
 b,w,k,s,q=W(t);c=G(b,w,k,s)
 if len(c)==1:
  z="".join(E(x) for x in c[0][0]);return z if z in l else l[0]
 c.sort(key=lambda m:-U(b,w,k,s,m));y=None;z=-100001
 for d in range(1,64):
  N[0]=0
  try:
   r=[];a=-100000
   for m in c:
    d2,e2,f2=P(b,w,k,s,m);u=-Y(d2,e2,f2,1-s,d-1,-100000,-a,1,0 if m[1] else q+1)
    r.append((u,m))
    if u>a:a=u
   r.sort(key=lambda t:-t[0]);z,y=r[0];c=[m for _,m in r]
   if abs(z)>99000:break
  except X:break
 if y is None:return l[0]
 z="".join(E(x) for x in y[0])
 return z if z in l else l[0]
U2=os.environ["MAKEFUN_ENV_URL"]
def O(p,y):
 r=R.Request(U2+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with R.urlopen(r) as z:return json.load(z)
while 1:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=O("/move",{"game":g["game"],"move":F(g["position"],g["legal_moves"])})
