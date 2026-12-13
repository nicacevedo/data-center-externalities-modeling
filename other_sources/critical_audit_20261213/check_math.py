"""Independent LP counterexamples; not a reproduction of the historical PSCC run."""
import json
import numpy as np
from scipy.optimize import linprog, brentq

def solve(D,y,s,C,k,cf,eta,dc,delta,mode='free'):
    y,s,C,k,cf=map(np.asarray,(y,s,C,k,cf))
    m=np.minimum(eta,k/cf) if mode=='free' else (np.full(2,eta) if mode=='firm' else k/cf)
    kink=(s[1]*(D+y[1])-s[0]*y[0])/sum(s) if sum(s)>0 else None
    cand=[0.,D]+([] if kink is None else [float(np.clip(kink,0,D))])
    def f(x):
        a=np.array([x,D-x]); return float(C@a+dc*(m@(a+y))+delta*max(s*(a+y)))
    best=min(cand,key=f)
    bounds=[(0,None)]*7
    if mode=='firm': bounds[2:4]=[(0,0)]*2
    if mode=='renewable': bounds[4:6]=[(0,0)]*2
    lp=linprog([*C,*k,eta,eta,delta],A_ub=[[-1,-1,0,0,0,0,0],[s[0],0,0,0,0,0,-1],[0,s[1],0,0,0,0,-1],[dc,0,-cf[0],0,-1,0,0],[0,dc,0,-cf[1],0,-1,0]],b_ub=[-D,-s[0]*y[0],-s[1]*y[1],-dc*y[0],-dc*y[1]],bounds=bounds,method='highs')
    assert lp.success,lp.message
    assert np.isclose(f(best),lp.fun,atol=1e-8,rtol=1e-9)
    return {'mode':mode,'xA_analytic':best,'xA_LP':float(lp.x[0]),'objective':f(best),'LP_objective':float(lp.fun),'kink':float(kink) if kink is not None else None,'kink_objective_if_feasible':f(kink) if kink is not None and 0<=kink<=D else None,'absolute_error':abs(f(best)-lp.fun)}

def main():
    firm=solve(10,[0,0],[1,1],[1,10],[10,10],[.5,.5],1,1,1,'firm')
    renewable=solve(10,[0,0],[1,1],[1,10],[.1,.1],[.5,.5],1,1,1,'renewable')
    infeasible=solve(10,[100,0],[1,1],[1,10],[10,10],[.5,.5],1,1,1,'firm')
    rng=np.random.default_rng(20261213); errors=[]
    for i in range(300):
        errors.append(solve(rng.uniform(1,100),rng.uniform(0,100,2),rng.uniform(0,5,2),rng.uniform(.01,20,2),rng.uniform(.01,15,2),rng.uniform(.05,1,2),rng.uniform(.01,10),rng.uniform(.1,1),rng.uniform(0,20),['free','firm','renewable'][i%3])['absolute_error'])
    # Fixed compute allocation (1,0), energy inequality, MAD epigraph u>=|10gA-gB|.
    lp=linprog([1,.1,5],A_ub=[[10,-1,-1],[-10,1,-1]],b_ub=[0,0],bounds=[(1,None),(0,None),(0,None)],method='highs')
    assert lp.success and np.allclose(lp.x,[1,10,0]); assert np.isclose(lp.fun,2)
    # Above-freezing wet-bulb equation (ASHRAE approximation); mirror legacy fallback arithmetic.
    def sat(t): return 611.21*np.exp((18.678-t/234.5)*t/(257.14+t))
    T=35.;rh=.2;P=101325.;pv=rh*sat(T); w=.621945*pv/(P-pv);ws=lambda t:.621945*sat(t)/(P-sat(t))
    td=brentq(lambda t:sat(t)-pv,-30,T); tw=brentq(lambda t:((2501-2.326*t)*ws(t)-1.006*(T-t))/(2501+1.86*T-4.186*t)-w,0,T)
    return {'two_region':{'firm_counterexample':firm,'renewable_counterexample':renewable,'infeasible_kink':infeasible,'random_cases':len(errors),'max_abs_objective_difference':max(errors)},'mad_artificial_energy':{'fixed_compute':[1,0],'grid_optimum':lp.x[:2].tolist(),'objective':float(lp.fun),'balanced_no_excess_objective':51.,'scope':'constructed fixed-allocation subproblem, not historical published result'},'psychrometric_fallback':{'T_C':T,'RH_true':rh,'RH_fallback':float(w/ws(T)),'wetbulb_fallback_C':float((T+td)/2),'wetbulb_reference_C':float(tw)},'recenter_example':{'input':[-1,3],'target_mean':1,'floor':0,'output_mean':1.5}}
if __name__=='__main__': print(json.dumps(main(),indent=2))
