import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
A=[8,2,5,8,11,14,18,0]
PB=[A[r]+(2 if 1<f<6 else 0)for r in range(8)for f in range(8)]
PW=[A[7-r]+(2 if 1<f<6 else 0)for r in range(8)for f in range(8)]
PK=[int(8-(abs(r-3.5)+abs(f-3.5)))*2 for r in range(8)for f in range(8)]
J=[]
for s in range(64):
 r,f=s>>3,s&7;J.append([((r+d)*8+f+e,(r+2*d)*8+f+2*e,d)for d,e in((1,-1),(1,1),(-1,-1),(-1,1))if 0<=r+2*d<8 and 0<=f+2*e<8])
NA=0xFEFEFEFEFEFEFEFE;NH=0x7F7F7F7F7F7F7F7F;DK=0xAA55AA55AA55AA55;MK=(1<<64)-1
N=0;B=60000;TT={};KL=[[0,0]for _ in range(128)]
class X(Exception):pass
def P(p):
 t,s,n=p.split();b=[0,0,0,0]
 for i,c in enumerate(t):
  r=i//4;f=(i%4)*2+(r&1);q=r*8+f
  if c!='.':b['bBwW'.index(c)]|=1<<q
 return b[0],b[1],b[2],b[3],s=='b'
def C(a,b,c,d,k):
 o=a|b|c|d;f=c|d;r=[]
 p=a|b
 while p:
  l=p&-p;s=l.bit_length()-1;p^=l;g=(b>>s)&1;S=[(s,(s,),0)]
  while S:
   u,y,v=S.pop();w=(o&~v)^(1<<y[0])^(1<<u)if len(y)>1 else o;z=0
   for m,t,d in J[u]:
    if(g or(d==1)==k)and((f>>m)&1)and not((v>>m)&1)and not((w>>t)&1):z=1;S.append((t,y+(t,),v|(1<<m)))
   if not z and len(y)>1:r.append((y,v))
 return r
def Q(a,b,c,d,k):
 o=a|b|c|d;e=~o&DK&MK;r=[]
 if k:x=((a&NA)<<7)&e;y=((a&NH)<<9)&e;u=((b&NA)<<7)&e;v=((b&NH)<<9)&e;w=((b&NH)>>7)&e;z=((b&NA)>>9)&e;D=((x,7),(y,9),(u,7),(v,9),(w,-7),(z,-9))
 else:x=((a&NH)>>7)&e;y=((a&NA)>>9)&e;u=((b&NH)>>7)&e;v=((b&NA)>>9)&e;w=((b&NA)<<7)&e;z=((b&NH)<<9)&e;D=((x,-7),(y,-9),(u,-7),(v,-9),(w,7),(z,9))
 for t,d in D:
  while t:
   l=t&-t;s=l.bit_length()-1;t^=l;r.append(((s-d,s),0))
 return r
def G(a,b,c,d,k):
 x=C(a,b,c,d,k);return x if x else Q(a,b,c,d,k)
def V(a,b,c,d,k,m):
 y,v=m;f,s=y[0],y[-1];g=(b>>f)&1;n=a&~(1<<f);o=b&~(1<<f)
 if g or((k and s>=56)or(not k and s<8)):o|=1<<s
 else:n|=1<<s
 return c&~v,d&~v,n,o
def E(a,b,c,d,k):
 m=PB if k else PW;e=PW if k else PB;s=5
 for x,t in((a,m),(b,PK)):
  while x:
   l=x&-x;s+=100+t[l.bit_length()-1]if t is m else 200+t[l.bit_length()-1];x^=l
 for x,t in((c,e),(d,PK)):
  while x:
   l=x&-x;s-=100+t[l.bit_length()-1]if t is e else 200+t[l.bit_length()-1];x^=l
 return s
def S(a,b,c,d,k,D,A2,B2,p):
 global N;N+=1
 if(N&1023)==0 and N>B:raise X
 if D<=0:return T(a,b,c,d,k,A2,B2,12)
 z=(a,b,c,d,k);t=TT.get(z);M=None
 if t and t[0]>=D:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>=B2:return t[2]
  if t[1]==2 and t[2]<=A2:return t[2]
  M=t[3]
 m=G(a,b,c,d,k)
 if not m:return-100000+p
 x,y=KL[p];m.sort(key=lambda v:(-9999 if v==M else-99*bin(v[1]).count('1')if v[1] else-50 if v==x else-40 if v==y else 0))
 w=-100000;W=m[0];a3=A2
 for v in m:
  n,o,f,g=V(a,b,c,d,k,v);u=-S(n,o,f,g,not k,D-1,-B2,-a3,p+1)
  if u>w:w=u;W=v
  if u>a3:a3=u
  if a3>=B2:
   if not v[1] and x!=v:KL[p][1]=x;KL[p][0]=v
   break
 f=0 if A2<w<B2 else 1 if w>=B2 else 2
 if len(TT)<50000:TT[z]=(D,f,w,W)
 return w
def T(a,b,c,d,k,A2,B2,q):
 global N;N+=1
 if(N&1023)==0 and N>B:raise X
 s=E(a,b,c,d,k)
 if s>=B2:return B2
 if s>A2:A2=s
 if q<=0:return A2
 m=C(a,b,c,d,k)
 if not m:return A2
 m.sort(key=lambda v:-bin(v[1]).count('1'))
 for v in m:
  n,o,f,g=V(a,b,c,d,k,v);u=-T(n,o,f,g,not k,-B2,-A2,q-1)
  if u>=B2:return B2
  if u>A2:A2=u
 return A2
def H(a,b,c,d,k):
 global N
 if k:o,p,e,f=a,b,c,d
 else:o,p,e,f=c,d,a,b
 m=G(o,p,e,f,k)
 if len(m)==1:return m[0][0]
 N=0;TT.clear();w=m[0][0]
 try:
  for D in range(1,64):
   A2=-100000;z=w
   for v in m:
    n,o2,f2,g=V(o,p,e,f,k,v);u=-S(n,o2,f2,g,not k,D-1,-100000,-A2,1)
    if u>A2:A2=u;z=v[0]
   w=z
   if A2>99900:break
 except X:pass
 return w
def R(q,y):
 r=urllib.request.Request(U+q,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r)as s:return json.load(s)
while True:
 g=R("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  a,b,c,d,k=P(g["position"]);h=H(a,b,c,d,k);t=''.join(F[s&7]+str((s>>3)+1)for s in h)
  if t not in g["legal_moves"]:t=g["legal_moves"][0]
  g=R("/move",{"game":g["game"],"move":t})
 print("game %s: %s"%(g["game"],g.get("outcome")),file=sys.stderr)
print("done",file=sys.stderr)
