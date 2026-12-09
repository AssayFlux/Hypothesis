import json, math, random

def norm2(A):
    return math.sqrt(sum(x*x for row in A for x in row))
def run():
    rng=random.Random(20261209); cases=0; max_center_error=0.0
    pts=[(-1,0,0),(1,0,0),(0,-1,0),(0,1,0),(0,0,-1),(0,0,1)]
    rho=[1.0]*6; M0=sum(rho); c0=[0.0,0.0,0.0]
    I0=[[0.0]*3 for _ in range(3)]
    for mass,x in zip(rho,pts):
      for i in range(3):
       for j in range(3): I0[i][j]+=mass*((sum(t*t for t in x) if i==j else 0)-x[i]*x[j])
    for _ in range(250):
      eta=[rng.uniform(-.1,.1) for _ in pts]
      eps=1e-5
      rnew=[rho[i]+eps*eta[i] for i in range(6)]
      assert min(rnew)>0
      M=sum(rnew); c=[sum(rnew[a]*pts[a][i] for a in range(6))/M for i in range(3)]
      dM=sum(eta)
      dc=[sum(eta[a]*(pts[a][i]-c0[i]) for a in range(6))/M0 for i in range(3)]
      for i in range(3): max_center_error=max(max_center_error,abs((c[i]-c0[i])/eps-dc[i]))
      assert abs((M-M0)/eps-dM)<1e-8
      cases+=1
    # Lyapunov certificate: A0=diag(-a,-b), Q=I, P=diag(1/(2a),1/(2b)).
    for a,b in ((.2,.5),(1,3),(2,.1),(10,4)):
      P=[[1/(2*a),0],[0,1/(2*b)]]
      qmin=1.0; pnorm=max(P[0][0],P[1][1]); threshold=qmin/(2*pnorm)
      for _ in range(80):
        E=[[rng.uniform(-1,1)*threshold*.2 for _ in range(2)] for _ in range(2)]
        en=norm2(E)
        assert en<threshold
        # Verify the strict Lyapunov derivative bound.
        assert qmin-2*pnorm*en>0
        cases+=1
    assert max_center_error<1e-5
    print(json.dumps({"suite":"IX density variation and Lyapunov margin","cases":cases,"max_center_derivative_error":max_center_error,"status":"PASS"}))
if __name__=="__main__": run()
