import http.client as H,json as j,os,sys
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
A=U.split("://",1)[-1].split("/",1)[0].split(":")
C=H.HTTPConnection(A[0],int(A[1])if len(A)>1 else 80)
def p(a,b):
 C.request("POST",a,j.dumps(b));r=C.getresponse()
 return j.loads(r.read())
ST=[[-1]*4 for _ in range(32)];JP=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:ST[s][d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:JP[s][d]=x*4+y//2
MP=[0]*32;KP=[0]*32;CR=(4026531840,15)
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;v=(0,0,2,4,7,11,16,0)[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 MP[s]=v;KP[s]=3*(min(f,7-f)+min(r,7-r))-6
def E(b,w,k,d):
 m=q=n=0
 for x,sg in((b,1),(w,-1)):
  while x:
   l=x&-x;s=l.bit_length()-1;x^=l;n+=1;t=31-s if sg<0 else s
   if k>>s&1:m+=160*sg;q+=KP[t]*sg
   else:m+=100*sg;q+=MP[t]*sg
 v=m+q+m*(24-n)//80
 return v+4 if d==0 else 4-v
def u(a,s,kg,oc,th,tk,o,sd,pa):
 f=False
 for d in range(4):
  if not kg and d//2!=sd:continue
  l=JP[s][d]
  if l<0 or oc>>l&1:continue
  m=ST[s][d]
  if not th>>m&1:continue
  f=True;t=tk|1<<m
  if not kg and CR[sd]>>l&1:o.append((a,l,t,pa+(l,)))
  else:u(a,l,kg,oc^1<<m,th^1<<m,t,o,sd,pa+(l,))
 if not f and tk:o.append((a,s,tk,pa))
def G(b,w,k,sd):
 us=b if sd==0 else w;th=w if sd==0 else b;oc=b|w;o=[];m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;u(q,q,1 if k>>q&1 else 0,oc^l,th,0,o,sd,(q,))
 if o:
  z=set();r=[]
  for mv in o:
   if (mv[1],mv[2]) not in z:z.add((mv[1],mv[2]));r.append(mv)
  return r
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=k>>q&1
  for d in range(4):
   if not kg and d//2!=sd:continue
   t=ST[q][d]
   if t>=0 and not oc>>t&1:o.append((q,t,0,(q,t)))
 return o
def A(b,w,k,sd,f,t,c):
 if sd==0:nb=b^1<<f|1<<t;nw=w&~c
 else:nw=w^1<<f|1<<t;nb=b&~c
 nk=k&~c
 if k>>f&1:nk^=1<<f|1<<t
 elif CR[sd]>>t&1:nk|=1<<t
 return nb,nw,nk
class X(Exception):pass
V=[0];L=[0];D={};K=[0]*256
M=100000
def S(b,w,k,sd,q,pl,gl,dp,a,be):
 V[0]+=1
 if L[0] and V[0]>=L[0]:raise X
 if q>=40:return 0
 ms=G(b,w,k,sd)
 if not ms:return -M+pl
 if gl>=400:return 0
 if dp<=0 and not ms[0][2]:return E(b,w,k,sd)
 key=b|w<<32|k<<64|sd<<96|q<<97
 e=D.get(key);tm=-1;tc=0;tt=0
 if e:
  tm,tt,tc=e[3],e[4],e[5]
  if e[0]>=dp:
   s=e[1]
   if e[2]==1:return s
   if e[2]==2 and s>=be:return s
   if e[2]==3 and s<=a:return s
 ms.sort(key=lambda mv:1000000*(mv[:3]==(tm,tt,tc))+mv[2].bit_count()*16+(300 if (mv[0]|mv[1]<<5)in(K[pl*2],K[pl*2+1]) else 0),reverse=True)
 a0=a;bs=-M-1;bm=ms[0]
 for i,mv in enumerate(ms):
  f,t,c=mv[0],mv[1],mv[2]
  nb,nw,nk=A(b,w,k,sd,f,t,c)
  z=(-be,-a)if i==0 else(-a-1,-a)
  s=-S(nb,nw,nk,1-sd,0 if c else q+1,pl+1,gl+1,dp-1,*z)
  if i and a<s<be:s=-S(nb,nw,nk,1-sd,0 if c else q+1,pl+1,gl+1,dp-1,-be,-a)
  if s>bs:bs=s;bm=mv
  if s>a:a=s
  if a>=be:
   if not c:K[pl*2+1]=K[pl*2];K[pl*2]=f|t<<5
   break
 fl=3 if bs<=a0 else 2 if bs>=be else 1
 D[key]=(dp,bs,fl,bm[0],bm[1],bm[2])
 return bs
def R(b,w,k,sd,q,gl):
 if len(D)>300000:D.clear()
 ms=G(b,w,k,sd)
 if len(ms)==1:return ms[0]
 od=[(m,0) for m in ms]
 bm=od[0][0];V[0]=0
 for d in range(1,13):
  L[0]=0 if d==1 else 15000
  try:
   al=-M-1
   for i,(m,_) in enumerate(od):
    nb,nw,nk=A(b,w,k,sd,m[0],m[1],m[2])
    sc=-S(nb,nw,nk,1-sd,0 if m[2] else q+1,1,gl+1,d-1,-M-1,-al)
    od[i]=(m,sc)
    if sc>al:al=sc
   od.sort(key=lambda z:-z[1]);bm=od[0][0]
  except X:break
 return bm
def B(s):
 b=w=k=0
 for i,ch in enumerate(s[:32]):
  z=".bBwW".find(ch)
  if z:
   if z<3:b|=1<<i
   else:w|=1<<i
   if z%2==0:k|=1<<i
 return b,w,k
while True:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  q=g["position"].split();b,w,k=B(q[0]);sd=0 if q[1]=="b" else 1
  f,t,c,pa=R(b,w,k,sd,int(q[2]),g["plies"])
  mv="".join("abcdefgh"[(x%4)*2+(x//4)%2]+str(x//4+1) for x in pa)
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=p("/move",{"game":g["game"],"move":mv})
