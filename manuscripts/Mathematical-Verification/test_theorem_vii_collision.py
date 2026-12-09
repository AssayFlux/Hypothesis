import json,math,random
def d(a,b):return sum(x*y for x,y in zip(a,b))
def cr(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def run():
 r=random.Random(20261209);n=0;err=0.
 for _ in range(400):
  m=r.uniform(.2,20);I=[r.uniform(.1,8) for _ in range(3)];q=[r.uniform(-1,1) for _ in range(3)];z=math.sqrt(d(q,q));q=[x/z for x in q];p=[r.uniform(-1,1) for _ in range(3)];v=[r.uniform(-3,3) for _ in range(3)];w=[r.uniform(-3,3) for _ in range(3)];vn=d(q,[v[i]+cr(w,p)[i] for i in range(3)])
  if vn>=0:continue
  rn=cr(p,q);W=1/m+sum(rn[i]**2/I[i] for i in range(3))
  for e in (0.,.25,.5,1.):
   lam=-(1+e)*vn/W;vp=[v[i]+lam*q[i]/m for i in range(3)];wp=[w[i]+lam*rn[i]/I[i] for i in range(3)];v2=d(q,[vp[i]+cr(wp,p)[i] for i in range(3)]);err=max(err,abs(v2+e*vn));assert abs(v2+e*vn)<1e-10 and .5*(1-e*e)*vn*vn/W>=0;n+=1
 assert n>100;print(json.dumps({'suite':'VII impact','cases':n,'max_error':err,'status':'PASS'}))
if __name__=='__main__':run()
