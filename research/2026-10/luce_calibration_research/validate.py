from __future__ import annotations
import json, time
from pathlib import Path
from itertools import permutations
import numpy as np
from scipy.linalg import null_space, eigh
from prototype import inclusion, hessian, preconditioner, calibrate, calibrate_cg, logtime_rule


def enumerate_luce(theta, k):
    w=np.exp(theta); n=len(w); pi=np.zeros(n); H=np.zeros((n,n))
    for seq in permutations(range(n),k):
        alive=np.ones(n,dtype=bool); prob=1.; score=np.zeros(n)
        for i in seq:
            norm=w[alive].sum()
            prob*=w[i]/norm
            score[alive]-=w[alive]/norm
            score[i]+=1
            alive[i]=False
        mask=~alive
        pi[mask]+=prob
        H[mask]+=prob*score
    return pi,H


def run():
    rng=np.random.default_rng(20261024)
    report={'description':'Floating-point research validation; not interval certification.'}
    p_errors=[]; h_errors=[]; hv_errors=[]; curves=[]
    for n in range(3,8):
        for k in sorted(set((1,n//2,n-1))):
            th=rng.uniform(-1.5,1.5,n); th-=th.mean()
            p0,H0=enumerate_luce(th,k)
            p1=inclusion(th,k,order=24)
            H1=hessian(th,k,order=24)
            p_errors.append(np.max(abs(p0-p1))); h_errors.append(np.max(abs(H0-H1)))
            v=rng.normal(size=n)
            _,hv=inclusion(th,k,direction=v,order=24)
            hv_errors.append(np.max(abs(H0@v-hv)))
    report['enumeration_checks']={'cases':len(p_errors),'max_marginal_error':float(max(p_errors)),
        'max_hessian_entry_error':float(max(h_errors)), 'max_hvp_error':float(max(hv_errors))}
    # Exact-law enumeration used on both sides of Hessian comparison.
    slack=[]
    for _ in range(40):
        n=6; k=int(rng.integers(1,n))
        th=rng.normal(size=n); h=rng.uniform(-.2,.2,n)
        H0=enumerate_luce(th,k)[1]; H1=enumerate_luce(th+h,k)[1]
        idx=np.triu_indices(n,1)
        ratio=(-H1[idx])/(-H0[idx])
        beta=(k+1)*np.ptp(h)
        slack.append(max(float(np.max(np.log(ratio))-beta),float(np.max(-np.log(ratio))-beta)))
    report['hessian_comparison_checks']={'cases':40,'maximum_log_bound_violation':max(slack)}
    cal=[]
    targets=[np.array([.2,.4,.6,.8]),np.linspace(.05,.95,10),np.array([1e-4,.03,.2,.77,.9999])]
    # Third target sums to 2 and exercises both low and high probabilities.
    for p in targets:
        start=time.perf_counter()
        th,hist=calibrate(p,order=24)
        pcheck=inclusion(th,round(p.sum()),order=36)
        cal.append({'n':len(p),'k':round(p.sum()),'target':p.tolist(),
                    'iterations':len(hist)-1,'max_residual_finer_rule':float(np.max(abs(pcheck-p))),
                    'seconds':time.perf_counter()-start,'weights_max_normalized':np.exp(th-th.max()).tolist(),
                    'history':hist})
    report['calibration_checks']=cal
    for n in (12,24,48):
        k=n//2; th=np.log(np.linspace(1.,3.,n))
        H=hessian(th,k,order=24); H=(H+H.T)/2
        L,a,tau=preconditioner(th,k)
        Q=null_space(np.ones((1,n)))
        lam=eigh(Q.T@H@Q,Q.T@L@Q,eigvals_only=True)
        idx=np.triu_indices(n,1)
        edgeerr=np.max(abs(H[idx]/L[idx]-1))
        curves.append({'n':n,'k':k,'weight_ratio':3.,'min_preconditioned_eigenvalue':float(lam[0]),
            'max_preconditioned_eigenvalue':float(lam[-1]),'condition_number':float(lam[-1]/lam[0]),
            'max_relative_conductance_error':float(edgeerr)})
    report['preconditioner_checks']=curves
    checks=[]
    for n in (32,64,128):
        p=np.linspace(.1,.9,n)
        start=time.perf_counter()
        th,hist=calibrate_cg(p,order=24)
        err=float(np.max(np.abs(inclusion(th,n//2,order=36)-p)))
        checks.append({'n':n,'k':n//2,'iterations':len(hist)-1,
            'total_cg_iterations':sum(x['cg_iterations'] for x in hist),
            'max_residual_finer_rule':err,'seconds':time.perf_counter()-start,
            'history':hist})
    report['matrix_free_checks']=checks
    return report

if __name__=='__main__':
    report=run()
    with open(Path(__file__).with_name('validation_results.json'),'w') as f:
        json.dump(report,f,indent=2)
    print(json.dumps(report,indent=2))
