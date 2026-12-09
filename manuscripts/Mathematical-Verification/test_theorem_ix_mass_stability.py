import json
def run():
 pts=[(-1,0,0),(1,0,0),(0,-1,0),(0,1,0),(0,0,-1),(0,0,1)];n=0
 for ms in ([1]*6,[2,1,1,1,1,1],[1,2,3,4,5,6]):
  M=sum(ms);c=[sum(m*p[k] for m,p in zip(ms,pts))/M for k in range(3)];I=[[0.]*3 for _ in range(3)]
  for m,p in zip(ms,pts):
   x=[p[k]-c[k] for k in range(3)]
   for i in range(3):
    for j in range(3):I[i][j]+=m*((sum(t*t for t in x) if i==j else 0)-x[i]*x[j])
  assert all(abs(I[i][j]-I[j][i])<1e-12 for i in range(3) for j in range(3)) and all(I[i][i]>0 for i in range(3));n+=1
 for eig,s in [((-3.,-1.),True),((-1.,0.),False),((.1,-2.),False),((-1e-6,-2.),True)]:assert all(x<0 for x in eig)==s;n+=1
 print(json.dumps({'suite':'IX inertia/stability','cases':n,'status':'PASS'}))
if __name__=='__main__':run()
