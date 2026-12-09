import json, math, random

def mat_add(A,B): return [[A[i][j]+B[i][j] for j in range(3)] for i in range(3)]
def mat_scale(A,s): return [[s*x for x in row] for row in A]
def mat_norm(A): return math.sqrt(sum(x*x for row in A for x in row))
def eigenvalues_sym(A):
    M=[row[:] for row in A]
    for _ in range(80):
        p,q=max(((0,1),(0,2),(1,2)),key=lambda ij:abs(M[ij[0]][ij[1]]))
        if abs(M[p][q])<1e-13: break
        tau=(M[q][q]-M[p][p])/(2*M[p][q])
        t=(1 if tau>=0 else -1)/(abs(tau)+math.sqrt(1+tau*tau))
        cs=1/math.sqrt(1+t*t); sn=t*cs
        app=M[p][p]; aqq=M[q][q]; apq=M[p][q]
        M[p][p]=app-t*apq; M[q][q]=aqq+t*apq; M[p][q]=M[q][p]=0.0
        for r in range(3):
            if r not in (p,q):
                arp=M[r][p]; arq=M[r][q]
                M[r][p]=M[p][r]=cs*arp-sn*arq
                M[r][q]=M[q][r]=sn*arp+cs*arq
    return sorted([M[i][i] for i in range(3)])

def inertia(masses,pts):
    M=sum(masses)
    c=[sum(m*p[i] for m,p in zip(masses,pts))/M for i in range(3)]
    I=[[0.0]*3 for _ in range(3)]
    for m,p in zip(masses,pts):
        r=[p[i]-c[i] for i in range(3)]; r2=sum(x*x for x in r)
        for i in range(3):
            for j in range(3): I[i][j]+=m*((r2 if i==j else 0)-r[i]*r[j])
    return M,c,I

def run():
    rng=random.Random(20261209)
    pts=[(1,0,0),(-1,0,0),(0,2,0),(0,-2,0),(0,0,3),(0,0,-3)]
    rho=[1.0]*6
    M0,c0,I0=inertia(rho,pts)
    assert max(abs(x) for x in c0)<1e-14
    lam0=eigenvalues_sym(I0); assert lam0[0]<lam0[1]<lam0[2]
    eta=[rng.uniform(-.08,.08) for _ in pts]
    dM=sum(eta)
    m_eta=[sum(eta[j]*pts[j][i] for j in range(6)) for i in range(3)]
    dI=[[0.0]*3 for _ in range(3)]
    for mass,p in zip(eta,pts):
        r2=sum(x*x for x in p)
        for i in range(3):
            for j in range(3): dI[i][j]+=mass*((r2 if i==j else 0)-p[i]*p[j])
    K=mat_norm(dI); m2=sum(x*x for x in m_eta)
    cases=0; max_expansion_error=0.0; min_margin=float("inf")
    for eps in [1e-4,2e-4,5e-4,1e-3,2e-3]:
        masses=[rho[i]+eps*eta[i] for i in range(6)]
        assert min(masses)>0
        M,c,Iexact=inertia(masses,pts)
        R=[[eps*eps/M*((m2 if i==j else 0)-m_eta[i]*m_eta[j]) for j in range(3)] for i in range(3)]
        predicted=[[I0[i][j]+eps*dI[i][j]-R[i][j] for j in range(3)] for i in range(3)]
        err=max(abs(Iexact[i][j]-predicted[i][j]) for i in range(3) for j in range(3))
        max_expansion_error=max(max_expansion_error,err); assert err<2e-11
        bound=abs(eps)*K+eps*eps*m2/M
        gap_min=min(lam0[1]-lam0[0],lam0[2]-lam0[1])
        if 2*bound<gap_min:
            lam=eigenvalues_sym(Iexact)
            assert lam[0]<lam[1]<lam[2]
            min_margin=min(min_margin,gap_min-2*bound)
        cases+=1
    # Intermediate-axis linearization has eigenvalues +/- the predicted growth rate.
    I1,I2,I3=lam0; Omega=2.3
    growth=abs(Omega)*math.sqrt((I3-I2)*(I2-I1)/(I1*I3))
    a=(I3-I2)*Omega/I1; b=(I2-I1)*Omega/I3
    assert abs(math.sqrt(a*b)-growth)<1e-13 and growth>0
    # Uniform density scaling preserves principal ordering, but fixed-L spin scales inversely.
    factor=1.7
    scaled=[factor*x for x in lam0]
    assert scaled[0]<scaled[1]<scaled[2]
    L=4.2
    assert abs((L/scaled[1])/(L/lam0[1])-1/factor)<1e-14
    # Symmetric density mode: centre fixed, principal axes unchanged, exact crossing candidates.
    eta_sym=[.05,.05,-.02,-.02,.01,.01]
    Mbase,cbase,Ibase=inertia(rho,pts)
    _,_,dIsym=inertia(eta_sym,pts)  # signed weights are allowed for the derivative calculation
    assert max(abs(sum(eta_sym[j]*pts[j][i] for j in range(6))) for i in range(3))<1e-14
    dvals=[dIsym[2][2],dIsym[1][1],dIsym[0][0]]  # sorted principal axes are z, y, x for this point cloud
    base=eigenvalues_sym(Ibase)
    eps=1e-5
    Iplus=[[Ibase[i][j]+eps*dIsym[i][j] for j in range(3)] for i in range(3)]
    plus=eigenvalues_sym(Iplus)
    # Keep the test in the no-crossing region.
    assert plus[0]<plus[1]<plus[2]
    Lfixed=3.7
    def growth_rate(vals):
        i1,i2,i3=vals
        return abs(Lfixed)/i2*math.sqrt((i3-i2)*(i2-i1)/(i1*i3))
    i1,i2,i3=base
    d1,d2,d3=dvals
    log_derivative=(-d2/i2+.5*((d3-d2)/(i3-i2)+(d2-d1)/(i2-i1)-d1/i1-d3/i3))
    finite_derivative=(growth_rate(plus)-growth_rate(base))/eps
    assert abs(finite_derivative-growth_rate(base)*log_derivative)<2e-5
    # Exact roots of the two affine principal-moment gaps for this symmetric mode.
    candidates=[]
    if abs(d2-d1)>1e-14: candidates.append(-(i2-i1)/(d2-d1))
    if abs(d3-d2)>1e-14: candidates.append(-(i3-i2)/(d3-d2))
    assert all(math.isfinite(x) for x in candidates)
    print(json.dumps({"suite":"IX density-to-inertia expansion and intermediate-axis stability margin","density_cases":cases,"max_exact_inertia_expansion_error":max_expansion_error,"reference_principal_moments":lam0,"intermediate_axis_growth_rate":growth,"minimum_certified_gap_margin":min_margin,"uniform_density_scale_factor":factor,"status":"PASS"}))
if __name__=="__main__": run()
