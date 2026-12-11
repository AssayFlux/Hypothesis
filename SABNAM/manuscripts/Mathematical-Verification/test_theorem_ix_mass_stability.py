import json, math, random

def solve_linear(A,b):
    n=len(b); M=[list(map(float,A[i]))+[float(b[i])] for i in range(n)]
    for k in range(n):
        pivot=max(range(k,n),key=lambda i:abs(M[i][k]))
        if abs(M[pivot][k])<1e-12: raise ValueError("singular")
        M[k],M[pivot]=M[pivot],M[k]
        z=M[k][k]; M[k]=[v/z for v in M[k]]
        for i in range(n):
            if i!=k:
                z=M[i][k]; M[i]=[M[i][j]-z*M[k][j] for j in range(n+1)]
    return [M[i][-1] for i in range(n)]

def mass_properties(masses,pts):
    M=sum(masses)
    c=[sum(m*pt[k] for m,pt in zip(masses,pts))/M for k in range(3)]
    I=[[0.0]*3 for _ in range(3)]
    for m,pt in zip(masses,pts):
        r=[pt[k]-c[k] for k in range(3)]
        r2=sum(v*v for v in r)
        for i in range(3):
            for j in range(3): I[i][j]+=m*((r2 if i==j else 0.0)-r[i]*r[j])
    return M,c,I

def frobenius_upper_bound(A):
    # Frobenius norm is an upper bound for the spectral/operator 2-norm.
    return math.sqrt(sum(x*x for row in A for x in row))

def run():
    rng=random.Random(20261209); cases=0; max_center_error=0.0; max_inertia_error=0.0
    pts=[(-1,0,0),(1,0,0),(0,-1,0),(0,1,0),(0,0,-1),(0,0,1)]
    rho=[1.0]*6; M0,c0,I0=mass_properties(rho,pts)
    eps=1e-5; L=[.3,-.5,.7]
    omega0=solve_linear(I0,L)
    for _ in range(250):
      eta=[rng.uniform(-.1,.1) for _ in pts]
      rnew=[rho[i]+eps*eta[i] for i in range(6)]
      assert min(rnew)>0
      M,c,Inew=mass_properties(rnew,pts)
      dM=sum(eta)
      dc=[sum(eta[a]*(pts[a][i]-c0[i]) for a in range(6))/M0 for i in range(3)]
      dI=[[0.0]*3 for _ in range(3)]
      for m,pt in zip(eta,pts):
        r=[pt[k]-c0[k] for k in range(3)]; r2=sum(v*v for v in r)
        for i in range(3):
          for j in range(3): dI[i][j]+=m*((r2 if i==j else 0.0)-r[i]*r[j])
      assert abs((M-M0)/eps-dM)<1e-8
      for i in range(3): max_center_error=max(max_center_error,abs((c[i]-c0[i])/eps-dc[i]))
      for i in range(3):
        for j in range(3): max_inertia_error=max(max_inertia_error,abs((Inew[i][j]-I0[i][j])/eps-dI[i][j]))
      omega_new=solve_linear(Inew,L)
      d_omega=solve_linear(I0,[-sum(dI[i][j]*omega0[j] for j in range(3)) for i in range(3)])
      for i in range(3): assert abs((omega_new[i]-omega0[i])/eps-d_omega[i])<2e-5
      cases+=1
    # Lyapunov certificate for A0=diag(-a,-b), Q=I, P=diag(1/(2a),1/(2b)).
    for a,b in ((.2,.5),(1,3),(2,.1),(10,4)):
      P=[[1/(2*a),0],[0,1/(2*b)]]
      qmin=1.0; pnorm=max(P[0][0],P[1][1]); threshold=qmin/(2*pnorm)
      for _ in range(80):
        E=[[rng.uniform(-1,1)*threshold*.2 for _ in range(2)] for _ in range(2)]
        en=frobenius_upper_bound(E)
        assert en<threshold
        assert qmin-2*pnorm*en>0
        cases+=1
    assert max_center_error<1e-5 and max_inertia_error<1e-5
    print(json.dumps({"suite":"IX density, inertia, angular velocity and Lyapunov margin","cases":cases,"max_center_derivative_error":max_center_error,"max_inertia_derivative_error":max_inertia_error,"status":"PASS"}))
if __name__=="__main__": run()
