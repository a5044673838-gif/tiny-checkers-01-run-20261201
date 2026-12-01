import json as j,os,sys,urllib.request as q
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
N=[];S=[];V=[];W=[]
for s in range(32):
 r=s>>2;f=((s&3)<<1)|(r&1);a=[0]*4;b=[-1]*4
 for d,(o,e) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r2=r+o;f2=f+e
  if 0<=r2<8 and 0<=f2<8:
   m=r2*4+(f2>>1);b[d]=m
   if 0<=r+2*o<8 and 0<=f+2*e<8:a[d]=(m,(r+2*o)*4+((f+2*e)>>1))
 N.append(tuple(a));S.append(tuple(b))
 V.append(100+7*r+10*(r==0)+4*(f in(3,4)));W.append(300+4*(2<=f<=5))
T={};C=[0];L=60000;I=[0]*1024;M=[0]*128
class O(Exception):pass
def E(X,Y,K):
 v=0;m=X
 while m:
  c=m&-m;s=c.bit_length()-1;m^=c;v+=W[s] if K>>s&1 else V[s]
 m=Y
 while m:
  c=m&-m;s=c.bit_length()-1;m^=c;v-=W[31-s] if K>>s&1 else V[31-s]
 return v+v*(24-(X|Y).bit_count())//24
def J(s,B,W,K,d,c,f,o,k):
 F=W if d==0 else B;z=(0,1,2,3) if k else ((0,1) if d==0 else (2,3));a=0
 for t in z:
  g=N[s][t]
  if not g:continue
  m,l=g
  if F>>m&1 and not(B|W)>>l&1:
   a=1
   if d==0:B2=B^(1<<s)^(1<<l);W2=W^(1<<m)
   else:W2=W^(1<<s)^(1<<l);B2=B^(1<<m)
   if not k and l>>2==(7 if d==0 else 0):o.append((f,l,c|(1<<m),1));continue
   J(l,B2,W2,K,d,c|(1<<m),f,o,k)
 if not a and c:o.append((f,s,c,0))
def G(B,W,K,d):
 o=B if d==0 else W;p=[];m=o
 while m:
  c=m&-m;s=c.bit_length()-1;m^=c;J(s,B,W,K,d,0,s,p,K>>s&1)
 if p:return p
 m=o
 while m:
  c=m&-m;s=c.bit_length()-1;m^=c;k=K>>s&1
  for t in (0,1,2,3) if k else ((0,1) if d==0 else (2,3)):
   l=S[s][t]
   if l>=0 and not(B|W)>>l&1:p.append((s,l,0,1 if not k and l>>2==(7 if d==0 else 0) else 0))
 return p
def A(B,W,K,d,m):
 f,t,c,r=m;k=K>>f&1
 if d==0:B^=(1<<f)^(1<<t);W&=~c
 else:W^=(1<<f)^(1<<t);B&=~c
 K&=~(1<<f)
 if k or r:K|=1<<t
 return B,W,K
def Q(B,W,K,d,a,b,y):
 C[0]+=1
 if C[0]>L:raise O
 v=E(B,W,K)
 if d:v=-v
 v+=5
 if v>=b:return v
 if v>a:a=v
 if y>24:return a
 m=G(B,W,K,d)
 if not m:return -100000+y
 if not m[0][2]:return a
 m.sort(key=lambda z:-z[2].bit_count())
 for x in m:
  B2,W2,K2=A(B,W,K,d,x);v=-Q(B2,W2,K2,1-d,-b,-a,y+1)
  if v>=b:return v
  if v>a:a=v
 return a
def R(B,W,K,u,d,a,b,y):
 C[0]+=1
 if C[0]>L:raise O
 if d<=0:return Q(B,W,K,u,a,b,y)
 k=(B,W,K,u);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 m=G(B,W,K,u)
 if not m:return -100000+y
 t=e[3] if e else None
 h1=M[y*2];h2=M[y*2+1]
 m.sort(key=lambda z:(0 if z==t else 1,0 if z[0]*32+z[1]==h1 or z[0]*32+z[1]==h2 else 1,-z[2].bit_count(),-I[z[0]*32+z[1]]))
 s=-10**9;n=None;f=2
 for x in m:
  B2,W2,K2=A(B,W,K,u,x);v=-R(B2,W2,K2,1-u,d-1,-b,-a,y+1)
  if v>s:s=v;n=x
  if v>a:a=v;f=0
  if a>=b:
   f=1
   if x[2]==0:
    I[x[0]*32+x[1]]+=d*d;w=x[0]*32+x[1]
    if M[y*2]!=w:M[y*2+1]=M[y*2];M[y*2]=w
   break
 if len(T)>300000:T.clear()
 T[k]=(d,s,f,n)
 return s
def P(p):
 a=p.split();s=a[0];B=W=K=0
 for i,c in enumerate(s):
  if c=='b':B|=1<<i
  elif c=='B':B|=1<<i;K|=1<<i
  elif c=='w':W|=1<<i
  elif c=='W':W|=1<<i;K|=1<<i
 return B,W,K,0 if a[1]=='b' else 1
def H(n):return (ord(n[1])-49)*4+((ord(n[0])-97)>>1)
def D(B,W,K,d,v):
 q=[H(v[i:i+2]) for i in range(0,len(v),2)];f=q[0];t=q[-1];c=0
 for a,b in zip(q,q[1:]):
  ra=a>>2;fa=((a&3)<<1)|(ra&1);rb=b>>2;fb=((b&3)<<1)|(rb&1)
  if abs(rb-ra)==2:c|=1<<(((ra+rb)//2)*4+(((fa+fb)//2)>>1))
 return(f,t,c,1 if not K>>f&1 and t>>2==(7 if d==0 else 0)else 0)
def Z(p,b):
 r=q.Request(U+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(r) as x:return j.load(x)
 except q.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
def Y(p,l):
 if len(l)==1:return l[0]
 B,W,K,d=P(p);r=[(m,D(B,W,K,d,m)) for m in l];b=r[0][0];C[0]=0
 try:
  for e in(2,4,6,8,10,12):
   a=-10**9;c=None;s=-10**9
   for m,v in r:
    B2,W2,K2=A(B,W,K,d,v);x=-R(B2,W2,K2,1-d,e-1,-10**9,-a,1)
    if x>s:s=x;c=m
    if x>a:a=x
   b=c
 except O:pass
 return b
while 1:
 g=Z("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:m=Y(g["position"],g["legal_moves"])
  except Exception:m=g["legal_moves"][0]
  g=Z("/move",{"game":g["game"],"move":m})
