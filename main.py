import os
from math import gcd,isqrt,prod
S=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
P=prod(S)
E=None
def isp(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in (2,7,61) if n<4759123141 else (2,325,9375,28178,450775,9780504,1795265022):
  x=pow(a%n,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def pm1(n):
 global E
 if E is None:
  sv=bytearray(b'\x01')*2049;sv[0:2]=b'\x00\x00'
  for i in range(2,46):
   if sv[i]:sv[i*i::i]=b'\x00'*len(sv[i*i::i])
  E=1
  for p in range(2,2049):
   if sv[p]:
    q=p
    while q<=2048//p:q*=p
    E*=q
 return gcd(pow(2,E,n)-1,n)
def fac(m,out,hard):
 if m==1:return
 if gcd(m,P)>1:
  for p in S:
   while m%p==0:out.append(p);m//=p
  if m==1:return
 r=isqrt(m)
 if r*r==m:fac(r,out,hard);fac(r,out,hard);return
 if m<10201 or isp(m):out.append(m);return
 hard.append((m,out))
def pk(group,nxt,c=1):
 act=list(group);M=prod(m for m,_ in act);y=2;r=1;q=1
 while act:
  if r==2048:
   st=[]
   for m,out in act:
    g=pm1(m)
    if 1<g<m:fac(g,out,nxt);fac(m//g,out,nxt)
    else:st.append((m,out))
   act=st
   if not act:return
   M=prod(m for m,_ in act);y%=M;q=1
  x=y
  for _ in range(r):y=(y*y+c)%M
  k=0
  while k<r and act:
   ys=y;steps=min(128,r-k)
   for _ in range(steps//8):
    y=(y*y+c)%M;q*=x-y;y=(y*y+c)%M;q*=x-y
    y=(y*y+c)%M;q*=x-y;y=(y*y+c)%M;q*=x-y
    y=(y*y+c)%M;q*=x-y;y=(y*y+c)%M;q*=x-y
    y=(y*y+c)%M;q*=x-y;y=(y*y+c)%M;q=q*(x-y)%M
   for _ in range(steps%8):
    y=(y*y+c)%M;q=q*(x-y)%M
   g=gcd(q,M);k+=128
   if g>1:
    st=[]
    for m,out in act:
     gi=gcd(g,m)
     if 1<gi<m:fac(gi,out,nxt);fac(m//gi,out,nxt)
     elif gi==m:
      d=None;yy=ys%m
      for _ in range(256):
       yy=(yy*yy+c)%m;gg=gcd(x%m-yy,m)
       if 1<gg<m:d=gg;break
      if d is None:
       sub=[];pk([(m,out)],sub,c+1);nxt+=sub;continue
      fac(d,out,nxt);fac(m//d,out,nxt)
     else:st.append((m,out))
    act=st
    if act:M=prod(m for m,_ in act);y%=M;x%=M;q=1
  r*=2
name=os.listdir('/input')[0]
data=open('/input/'+name,'rb').read().split()
nums=list(map(int,data[1:1+int(data[0])]))
res=[];cache={};hard=[]
for x in nums:
 if x not in cache:cache[x]=[];fac(x,cache[x],hard)
 res.append(cache[x])
while hard:
 hard.sort(key=lambda t:-t[0]);nxt=[]
 for i in range(0,len(hard),6):pk(hard[i:i+6],nxt)
 hard=nxt
out=name[:-3]+'.out'
open('/output/'+out,'w').write('\n'.join(' '.join(map(str,sorted(r))) for r in res)+'\n')
