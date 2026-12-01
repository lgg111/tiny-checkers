import json,os,sys
from urllib.request import Request,urlopen
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
F="abcdefgh"
N=[];J=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;n=[];j=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+b;X,Y=r+2*a,f+2*b
  n.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  j.append(X*4+Y//2 if 0<=X<8 and 0<=Y<8 else -1)
 N.append(n);J.append(j)
PM=[int(c) for c in "00000110122123323443455456656886"]
PK=[int(c) for c in "22222332344345544554344323322222"]
T={};D=[0];G=50000
def P(s):
 b=k=w=q=0
 for i,c in enumerate(s):
  if c=="b":b|=1<<i
  elif c=="B":k|=1<<i
  elif c=="w":w|=1<<i
  elif c=="W":q|=1<<i
 return b,k,w,q
def C(b,k,w,q,s):
 o=b|k|w|q;e=w|q if s else b|k;h=b if s else w;x=k if s else q;d=(0,1)if s else(2,3);z=[];t=h|x
 while t:
  l=t&-t;i=l.bit_length()-1;t^=l;g=(x>>i)&1
  for a in((0,1,2,3)if g else d):
   j=J[i][a];n=N[i][a]
   if j>=0 and(e>>n)&1 and not(o>>j)&1:
    y=[(i,j,e,o,[j],[n],g)]
    while y:
     f,l2,E,O,p,v,g=y.pop();r=not g and l2//4==(7 if s else 0)
     if r:z.append((i,p,v));continue
     E2=E;O2=O
     for t2 in v:E2&=~(1<<t2);O2&=~(1<<t2)
     O2&=~(1<<f);O2|=1<<l2;u=0
     for a2 in((0,1,2,3)if g else d):
      j2=J[l2][a2];n2=N[l2][a2]
      if j2>=0 and(E2>>n2)&1 and not(O2>>j2)&1:u=1;y.append((l2,j2,E2,O2,p+[j2],v+[n2],g))
     if not u:z.append((i,p,v))
 return z
def M(b,k,w,q,s):
 z=C(b,k,w,q,s)
 if z:return z
 o=b|k|w|q;h=b if s else w;x=k if s else q;d=(0,1)if s else(2,3);z=[];t=h|x
 while t:
  l=t&-t;i=l.bit_length()-1;t^=l;g=(x>>i)&1
  for a in((0,1,2,3)if g else d):
   j=N[i][a]
   if j>=0 and not(o>>j)&1:z.append((i,[j],[]))
 return z
def A(b,k,w,q,s,m):
 f,p,v=m;l=p[-1]
 if s:
  if(b>>f)&1:
   b&=~(1<<f)
   if l//4==7:k|=1<<l
   else:b|=1<<l
  else:k&=~(1<<f);k|=1<<l
  for t in v:w&=~(1<<t);q&=~(1<<t)
 else:
  if(w>>f)&1:
   w&=~(1<<f)
   if l//4==0:q|=1<<l
   else:w|=1<<l
  else:q&=~(1<<f);q|=1<<l
  for t in v:b&=~(1<<t);k&=~(1<<t)
 return b,k,w,q
def V(b,k,w,q,s):
 e=0;t=b
 while t:
  l=t&-t;i=l.bit_length()-1;t^=l;e+=100+PM[i]
 t=k
 while t:
  l=t&-t;i=l.bit_length()-1;t^=l;e+=175+PK[i]
 t=w
 while t:
  l=t&-t;i=l.bit_length()-1;t^=l;e-=100+PM[31-i]
 t=q
 while t:
  l=t&-t;i=l.bit_length()-1;t^=l;e-=175+PK[31-i]
 e+=6*(b&15).bit_count()-6*(w&4026531840).bit_count()
 return e if s else -e
def R(b,k,w,q,s,a,e,n,d=0):
 D[0]+=1
 if D[0]>G:raise StopIteration
 if n>=40:return 0
 v=V(b,k,w,q,s)
 if v>=e:return e
 if v>a:a=v
 if d>12:return a
 z=C(b,k,w,q,s);z.sort(key=lambda m:-len(m[2]))
 for m in z:
  B,K,W2,Q2=A(b,k,w,q,s,m)
  c=-R(B,K,W2,Q2,not s,-e,-a,0,d+1)
  if c>=e:return e
  if c>a:a=c
 return a
def S(b,k,w,q,s,d,a,e,n,p=0):
 D[0]+=1
 if D[0]>G:raise StopIteration
 if n>=40:return 0
 if d<=0:return R(b,k,w,q,s,a,e,n)
 y=(b,k,w,q,s,d);t=T.get(y)
 if t:
  c,f,m=t
  if f==0:return c
  if f==1 and c>=e:return c
  if f==2 and c<=a:return c
 z=M(b,k,w,q,s)
 if not z:return -100000+p
 z.sort(key=lambda m:(0 if t and m==t[2] else 1,-len(m[2])))
 v=-10**9;B2=z[0];o=a
 for m in z:
  B,K,W2,Q2=A(b,k,w,q,s,m)
  c=-S(B,K,W2,Q2,not s,d-1,-e,-o,0 if m[2] else n+1,p+1)
  if c>v:v=c;B2=m
  if v>o:o=v
  if o>=e:break
 T[y]=(v,2 if v<=a else 1 if v>=e else 0,B2)
 return v
def Y(b,k,w,q,s,n):
 z=M(b,k,w,q,s)
 if not z:return None
 if len(z)==1:return z[0]
 T.clear();D[0]=0;r=z[0];d=1
 try:
  while d<31:
   S(b,k,w,q,s,d,-10**9,10**9,n);t=T.get((b,k,w,q,s,d))
   if t:r=t[2]
   d+=1
 except StopIteration:pass
 return r
def H(m):
 return "".join(F[(x%4)*2+(x//4)%2]+str(x//4+1) for x in[m[0]]+m[1])
def p(a,o):
 q=Request(U+a,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q) as r:return json.load(r)
 except Exception:sys.exit(1)
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=g["position"].split();B,K,W,Q=P(s[0]);c=s[1]=="b"
  m=Y(B,K,W,Q,c,int(s[2]))
  g=p("/move",{"game":g["game"],"move":H(m) if m else g["legal_moves"][0]})
