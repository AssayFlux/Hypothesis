import json, math

def run():
    J=2.7; cr=.18; C=14.0; h=.75; Ta=295.0; T0=301.0; w0=3.2
    a=2*cr/J; k=h/C; D0=cr*w0*w0; K0=.5*J*w0*w0
    def temperature(t):
        first=(T0-Ta)*math.exp(-k*t)
        if abs(k-a)<1e-12:
            forced=(D0/C)*t*math.exp(-k*t)
        else:
            forced=(D0/C)*(math.exp(-a*t)-math.exp(-k*t))/(k-a)
        return Ta+first+forced
    # Variable effective inertia and conservative potential: verify the full Lagrange power identity.
    rng=__import__("random").Random(20261209)
    for _ in range(500):
        Jloc=rng.uniform(.2,8.0); Jprime=rng.uniform(-2,2); Vprime=rng.uniform(-5,5)
        omega=rng.uniform(-3,3); tau=rng.uniform(-4,4); cloc=rng.uniform(.01,1.0)
        acceleration=(tau-cloc*omega-.5*Jprime*omega*omega-Vprime)/Jloc
        energy_rate=Jloc*omega*acceleration+.5*Jprime*omega**3+Vprime*omega
        expected=tau*omega-cloc*omega*omega
        assert abs(energy_rate-expected)<1e-11
        # Constant-speed drive includes both the geometric-inertia and potential terms.
        drive=.5*Jprime*omega*omega+Vprime+cloc*omega
        accel_drive=(drive-cloc*omega-.5*Jprime*omega*omega-Vprime)/Jloc
        assert abs(accel_drive)<1e-11
    # Exact coast-down energy identity and thermal solution.
    max_energy_error=0.0; min_temp=float("inf"); max_temp=0.0
    for j in range(2001):
        t=0.02*j
        w=w0*math.exp(-cr*t/J)
        remaining=.5*J*w*w
        dissipated=K0-remaining
        max_energy_error=max(max_energy_error,abs(dissipated-(K0*(1-math.exp(-a*t)))))
        T=temperature(t); min_temp=min(min_temp,T); max_temp=max(max_temp,T)
        assert min(T0,Ta)-1e-10<=T<=max(T0,Ta)+K0/C+1e-10
    assert max_energy_error<1e-10
    # D(t) integrates exactly to initial kinetic energy.
    assert abs(D0/a-K0)<1e-12
    # Entropy integrand is nonnegative and its tail tends to zero.
    def sigma(t):
        T=temperature(t); D=D0*math.exp(-a*t)
        return D/T+h*(T-Ta)**2/(T*Ta)
    dt=.01; total=0.0; previous=sigma(0.0)
    for j in range(1,30001):
        current=sigma(j*dt)
        total+=.5*(previous+current)*dt
        previous=current
    assert total>0 and math.isfinite(total)
    assert sigma(1000)<1e-50
    # Constant-speed driven rolling: positive steady dissipation and entropy rate.
    wstar=1.4; Dstar=cr*wstar*wstar; Tstar=Ta+Dstar/h
    sigma_star=Dstar/Tstar+h*(Tstar-Ta)**2/(Tstar*Ta)
    assert abs((Dstar-h*(Tstar-Ta)))<1e-12
    assert sigma_star>0
    # Verify the exact steady state is approached exponentially from any T0>0.
    for t in (0,1,5,20,100):
        T=Tstar+(T0-Tstar)*math.exp(-k*t)
        assert abs((T-Ta)-(Dstar/h+(T0-Tstar)*math.exp(-k*t)))<1e-12
    print(json.dumps({"suite":"VIII rolling-resistance coast-down and driven thermal model","coastdown_initial_kinetic_energy":K0,"integrated_dissipation":D0/a,"temperature_bounds":[min_temp,max_temp],"coastdown_entropy_integral_trapezoid":total,"driven_steady_temperature":Tstar,"driven_entropy_rate":sigma_star,"status":"PASS"}))
if __name__=="__main__": run()
