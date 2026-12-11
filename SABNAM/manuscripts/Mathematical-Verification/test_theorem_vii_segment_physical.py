import json, math, random

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def norm(a): return math.sqrt(dot(a,a))

def run():
    rng=random.Random(20261209); cases=0; min_gram_det=float("inf"); max_affine_error=0.0; max_measure_error=0.0
    c=[.21,-.13,.07]  # arbitrary COM offset; rank must not depend on its value
    for k in range(720):
        theta=2*math.pi*k/720
        y=.5*math.sin(theta)
        A=(-y+math.sqrt(y*y+2.0))/2.0
        B=A+y
        x=math.sqrt(max(0.0,A*A-y*y))
        z=math.sqrt(max(0.0,B*B-y*y))
        # All four sign charts of the tie curve.
        if k%2: x=-x
        if (k//2)%2: z=-z
        q=[x,y,z]
        assert abs(norm(q)-1)<2e-12
        assert abs(B-A-y)<2e-12 and abs(A*B-.5)<2e-12
        b0=[-x/A,-.5-y/A,0.0]
        b1=[0.0,.5-y/B,-z/B]
        d=[b1[i]-b0[i] for i in range(3)]
        assert abs(dot(d,q))<2e-11
        assert abs(norm(d)-math.sqrt(3))<2e-11
        r0=[b0[i]-c[i] for i in range(3)]
        r1=[b1[i]-c[i] for i in range(3)]
        row0=q+cross(r0,q)
        row1=q+cross(r1,q)
        diff=[row1[i]-row0[i] for i in range(6)]
        assert norm(diff[3:])>1e-8
        # Gram determinant of the two rows is positive iff they are independent.
        g00=dot(row0,row0); g11=dot(row1,row1); g01=dot(row0,row1)
        det=g00*g11-g01*g01
        min_gram_det=min(min_gram_det,det)
        assert det>1e-8
        # Rigid-body normal velocity is affine along the segment.
        u=[rng.uniform(-2,2) for _ in range(6)]
        g0=dot(row0,u); g1=dot(row1,u)
        for s in (0,.1,.25,.5,.9,1):
            rs=[(1-s)*r0[i]+s*r1[i] for i in range(3)]
            rows=q+cross(rs,q)
            gs=dot(rows,u)
            expected=(1-s)*g0+s*g1
            max_affine_error=max(max_affine_error,abs(gs-expected))
            assert abs(gs-expected)<2e-12
        # Any nonnegative discrete line-pressure measure has exact endpoint moments.
        atoms=[(rng.random(),rng.random()) for _ in range(12)]
        p0=sum((1-s)*w for s,w in atoms); p1=sum(s*w for s,w in atoms)
        direct=[0.0]*6
        for s,w in atoms:
            row=[(1-s)*row0[i]+s*row1[i] for i in range(6)]
            for i in range(6): direct[i]+=w*row[i]
        reduced=[p0*row0[i]+p1*row1[i] for i in range(6)]
        err=max(abs(direct[i]-reduced[i]) for i in range(6))
        max_measure_error=max(max_measure_error,err)
        assert err<2e-11
        cases+=1
    print(json.dumps({"suite":"VII physical oloid tie-segment contact rank and exact line-measure reduction","tie_samples":cases,"minimum_contact_gram_determinant":min_gram_det,"max_affine_velocity_error":max_affine_error,"max_measure_reduction_error":max_measure_error,"status":"PASS"}))
if __name__=="__main__": run()
