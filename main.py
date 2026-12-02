import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F=[(i%4)*2+(i//4)%2 for i in range(32)]
R=[i//4 for i in range(32)]
NM=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
ID={n:i for i,n in enumerate(NM)}
ST=[];JP=[];MD={}
for i in range(32):
 f,r=F[i],R[i];s=[];j=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  a,b=f+df,r+dr;c,d=f+2*df,r+2*dr
  s.append(b*4+(a-b%2)//2 if 0<=a<8 and 0<=b<8 else -1)
  if 0<=c<8 and 0<=d<8:
   m=b*4+(a-b%2)//2;l=d*4+(c-d%2)//2;j.append((m,l));MD[(i,l)]=m
  else:j.append(None)
 ST.append(s);JP.append(j)
CAP=24000
N=0;TT={}
D=lambda p:(0,1)if p==1 else(2,3)if p==-1 else range(4)
class A(Exception):pass
def ev(B,s):
 t=0
 for i,p in enumerate(B):
  if p==1:t+=100+7*R[i]
  elif p==2:t+=175+5-abs(F[i]-3)-abs(R[i]-3)
  elif p==-1:t-=100+7*(7-R[i])
  elif p==-2:t-=175+5-abs(F[i]-3)-abs(R[i]-3)
 return t*s
def caps(B,s,i,p,path,out):
 for d in D(p):
  j=JP[i][d]
  if not j:continue
  m,l=j
  if B[m]*s<0 and not B[l]:
   q=list(B);q[i]=0;q[m]=0
   if(p==1 and R[l]==7)or(p==-1 and R[l]==0):
    q[l]=2 if p>0 else -2;out.append(tuple(path+[l]));continue
   q[l]=p
   n=len(out);caps(q,s,l,p,path+[l],out)
   if len(out)==n:out.append(tuple(path+[l]))
def gen(B,s,conly=False):
 cp=[]
 for i,p in enumerate(B):
  if p*s>0:caps(B,s,i,p,[i],cp)
 if cp:return cp
 if conly:return[]
 mv=[]
 for i,p in enumerate(B):
  if p*s<=0:continue
  for d in D(p):
   t=ST[i][d]
   if t>=0 and not B[t]:mv.append((i,t))
 return mv
def ap(B,mv):
 B=list(B);p=B[mv[0]];B[mv[0]]=0
 for a,b in zip(mv,mv[1:]):
  if abs(R[b]-R[a])==2:B[MD[(a,b)]]=0
 if p==1 and R[mv[-1]]==7:p=2
 if p==-1 and R[mv[-1]]==0:p=-2
 B[mv[-1]]=p;return B
def iscap(mv):return abs(R[mv[1]]-R[mv[0]])==2
def anymove(B,s):
 for i,p in enumerate(B):
  if p*s<=0:continue
  for d in D(p):
   t=ST[i][d]
   if t>=0 and not B[t]:return True
 return False
def q(B,s,a,b,pl):
 global N;N+=1
 if N>CAP:raise A
 cp=gen(B,s,True)
 if cp:
  for m in cp:
   v=-q(ap(B,m),-s,-b,-a,pl+1)
   if v>=b:return b
   if v>a:a=v
  return a
 if not anymove(B,s):return-99999+pl
 st=ev(B,s)
 return b if st>=b else max(a,st)
def sr(B,s,d,a,b,nc,pl):
 global N;N+=1
 if N>CAP:raise A
 if nc>=40 or pl>=400:return 0
 k=(tuple(B),s,nc);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 mv=gen(B,s)
 if not mv:return-99999+pl
 if d<=0:return q(B,s,a,b,pl)
 ao=a;bm=None;tm=e[3]if e else None
 mv.sort(key=lambda m:-sum(100 if abs(x)==1 else 175 for x in(B[MD[(y,z)]]for y,z in zip(m,m[1:])if abs(R[z]-R[y])==2)))
 if tm in mv:mv.remove(tm);mv.insert(0,tm)
 for m in mv:
  v=-sr(ap(B,m),-s,d-1,-b,-a,0 if iscap(m)else nc+1,pl+1)
  if v>b:return b
  if v>a:a=v;bm=m
 if len(TT)>120000:TT.clear()
 TT[k]=(d,0 if a>ao and a<b else 1 if a>=b else 2,a,bm)
 return a
def choose(pos,legal,pl=0):
 global N;N=0
 B=[0]*32;s=1
 for i,c in enumerate(pos.split()[0]):
  B[i]=[0,1,2,-1,-2][".bBwW".find(c)]
 if pos.split()[1]=="w":s=-1
 nc=int(pos.split()[2])
 rt=[tuple(ID[m[i:i+2]]for i in range(0,len(m),2))for m in legal]
 if len(rt)==1:return legal[0]
 best=rt[0]
 for d in range(1,10):
  try:
   bs=None;ba=-10**9
   for m in rt:
    v=-sr(ap(B,m),-s,d-1,-10**9,10**9,0 if iscap(m)else nc+1,pl+1)
    if v>ba:ba=v;bs=m
   best=bs
  except A:break
 return NM[best[0]]+"".join(NM[x]for x in best[1:])
def post(a,b):
 q=urllib.request.Request(U+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{a}: HTTP {e.code} {e.read().decode(errors='replace')}")
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["plies"])})
  print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
 print("done",g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
if __name__=="__main__":main()
