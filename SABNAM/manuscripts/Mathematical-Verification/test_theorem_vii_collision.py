import itertools, json, random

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

def lcp_spd(W,q):
    n=len(q); solutions=[]
    for mask in itertools.product((0,1),repeat=n):
        active=[i for i,v in enumerate(mask) if v]; p=[0.0]*n
        if active:
            sub=[[W[i][j] for j in active] for i in active]
            sol=solve_linear(sub,[-q[i] for i in active])
            for i,v in zip(active,sol): p[i]=v
        w=[q[i]+sum(W[i][j]*p[j] for j in range(n)) for i in range(n)]
        if min(p)>=-1e-9 and min(w)>=-1e-9 and abs(sum(p[i]*w[i] for i in range(n)))<1e-7:
            solutions.append((p,w))
    assert solutions, "SPD LCP had no solution"
    p0,w0=solutions[0]
    for p,w in solutions[1:]:
        assert max(abs(a-b) for a,b in zip(p,p0))<1e-7
        assert max(abs(a-b) for a,b in zip(w,w0))<1e-7
    return p0,w0,len(solutions)

def run():
    rng=random.Random(20261209); cases=0; max_res=0.0; max_candidate_count=0
    for k in (1,2,3):
        for _ in range(180):
            B=[[rng.uniform(-1,1) for _ in range(k)] for _ in range(k)]
            W=[[sum(B[i][r]*B[j][r] for r in range(k))+(0.5 if i==j else 0.0) for j in range(k)] for i in range(k)]
            gminus=[-rng.uniform(.05,3.0) for _ in range(k)]
            for e in (0.0,.25,.5,1.0):
                p,w,nsol=lcp_spd(W,[(1+e)*v for v in gminus])
                max_candidate_count=max(max_candidate_count,nsol)
                assert min(p)>=-1e-8 and min(w)>=-1e-8
                assert abs(sum(x*y for x,y in zip(p,w)))<1e-7
                wp=[sum(W[i][j]*p[j] for j in range(k)) for i in range(k)]
                gp=[gminus[i]+wp[i] for i in range(k)]
                dT=sum(p[i]*gminus[i] for i in range(k))+.5*sum(p[i]*wp[i] for i in range(k))
                assert dT<=1e-8
                assert max(abs(w[i]-(gp[i]+e*gminus[i])) for i in range(k))<1e-8
                max_res=max(max_res,abs(sum(p[i]*w[i] for i in range(k))))
                cases+=1
    print(json.dumps({"suite":"VII SPD multi-contact complementarity, uniqueness and energy","cases":cases,"max_complementarity_residual":max_res,"max_equivalent_active_set_solutions":max_candidate_count,"status":"PASS"}))
if __name__=="__main__": run()
