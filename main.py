import json,os,sys,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
R=tuple(i//4 for i in range(32));F=tuple((i%4)*2+(i//4)%2 for i in range(32))
D=((1,1),(1,-1),(-1,1),(-1,-1));T={};C=[0];L=8000
def N(r,f):
 return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
def I(n):return(ord(n[1])-49)*4+(ord(n[0])-97)//2
def S(m):return"".join(chr(97+F[i])+str(R[i]+1)for i in m)
def G(b,s,i,p,t,o):
 r,f=R[i],F[i];q=0
 for dr,df in D if abs(p)==2 else((s,1),(s,-1)):
  m=N(r+dr,f+df);l=N(r+2*dr,f+2*df)
  if m>=0 and l>=0 and b[m]*s<0 and not b[l]:
   q=1;v=b[m];b[m]=0;b[i]=0;k=2*s if abs(p)==1 and R[l]==(7 if s>0 else 0) else p;b[l]=k
   if k!=p:o.append(tuple(t+[l]))
   else:G(b,s,l,k,t+[l],o)
   b[l]=0;b[i]=p;b[m]=v
 if not q and len(t)>1:o.append(tuple(t))
def M(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:G(b,s,i,p,[i],o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for dr,df in D if abs(p)==2 else((s,1),(s,-1)):
    j=N(R[i]+dr,F[i]+df)
    if j>=0 and not b[j]:o.append((i,j))
 return o
def A(b,m,s):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[z]-R[a])==2:c[N((R[a]+R[z])//2,(F[a]+F[z])//2)]=0
 c[m[-1]]=2*s if abs(p)==1 and R[m[-1]]==(7 if s>0 else 0) else p
 return c
def V(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;v=100 if abs(p)==1 else 160
   if abs(p)==1:v+=R[i]*7 if p>0 else(7-R[i])*7
   else:v+=8-abs(R[i]-3)-abs(F[i]-3)
   t+=v if p>0 else-v
 e=t*s
 return e+e*(24-n)//200
def K(b,m,s):
 v=0
 for a,z in zip(m,m[1:]):
  if abs(R[z]-R[a])==2:
   q=b[N((R[a]+R[z])//2,(F[a]+F[z])//2)];v+=100 if abs(q)==1 else 160
 if abs(b[m[0]])==1 and R[m[-1]]==(7 if s>0 else 0):v+=50
 return-v
class X(Exception):pass
def Q(b,s,d,a,e,y):
 C[0]+=1
 if C[0]>L:raise X
 k=(tuple(b),s);z=T.get(k)
 if z and z[0]>=d and z[3]:return z[1]
 ms=M(b,s)
 if not ms:return-99990+y
 if d<=0 and abs(R[ms[0][1]]-R[ms[0][0]])!=2:return V(b,s)
 ms.sort(key=lambda m:K(b,m,s))
 if z and z[2] in ms:ms.remove(z[2]);ms.insert(0,z[2])
 w=None
 for m in ms:
  v=-Q(A(b,m,s),-s,d-1,-e,-a,y+1)
  if v>=e:T[k]=(d,v,m,0);return v
  if v>a:a=v;w=m
 T[k]=(d,a,w,1)
 return a
def B(b,s,ms):
 if len(ms)<2:return ms[0]
 if len(T)>150000:T.clear()
 C[0]=0;r=ms[0]
 for d in range(1,10):
  try:
   a=-999999;w=r
   for m in sorted(ms,key=lambda m:K(b,m,s)):
    v=-Q(A(b,m,s),-s,d-1,-999999,-a,1)
    if v>a:a=v;w=m
   r=w
  except X:break
 return r
def P(p,y):
 q=urllib.request.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception:return None
def main():
 while True:
  g=P("/game",{})
  if not g or g.get("status")=="done":break
  while g.get("status")=="your_move":
   f=g["position"].split();bd=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in f[0]];s=1 if f[1]=="b" else-1;lg=g["legal_moves"]
   mv=B(bd,s,[tuple(I(n[j:j+2])for j in range(0,len(n),2))for n in lg])
   h=P("/move",{"game":g["game"],"move":S(mv)})
   if not h:h=P("/move",{"game":g["game"],"move":lg[0]})
   g=h or P("/game",{})
   if not g:break
  if g:print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
if __name__=="__main__":main()
