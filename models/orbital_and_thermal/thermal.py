import math, json
import numpy as np
from numpy.polynomial.legendre import leggauss

MU=3.986004418e14; RE=6371e3; J2=1.08263e-3; S0=1361.0; SIG=5.670374419e-8; G0=9.80665
D=9.0; L=60.0
A_side=math.pi*D*L; A_end=math.pi*(D/2)**2; A_wet=A_side+2*A_end
M_prop=1.5e6; OF=3.6
hfg=(OF/(1+OF))*213e3+(1/(1+OF))*510e3
ALB=0.30; OLR=237.0; Tsp=3.0
EPS_S=math.radians(23.44)

def sun_vec(lam):
    return np.array([math.cos(lam), math.sin(lam)*math.cos(EPS_S), math.sin(lam)*math.sin(EPS_S)])

def orb(inc, raan, u):
    ci,si=math.cos(inc),math.sin(inc); cO,sO=math.cos(raan),math.sin(raan); cu,su=math.cos(u),math.sin(u)
    return np.array([cO*cu - sO*su*ci, sO*cu + cO*su*ci, su*si])

def sso_inc(a):
    n=math.sqrt(MU/a**3); target=2*math.pi/(365.2422*86400)
    return math.acos(-target/(1.5*n*J2*(RE/a)**2))

def kepler(M,e):
    E=M
    for _ in range(60):
        E=E-(E-e*math.sin(E)-M)/(1-e*math.cos(E))
    return E

NX=10; gx,gw=leggauss(NX)

def earth_disk(p_hat, r, surf_normal, sv, lit):
    nE=-p_hat
    tmp=np.array([0,0,1.0]) if abs(nE[2])<0.9 else np.array([1.0,0,0])
    e1=np.cross(nE,tmp); e1/=np.linalg.norm(e1); e2=np.cross(nE,e1)
    rho=math.asin(RE/r)
    th=(gx+1)/2*rho; wth=gw*rho/2
    nph=2*NX
    ph=np.linspace(0,2*math.pi,nph,endpoint=False)
    Fir=0.0; alb=0.0
    for t,wt in zip(th,wth):
        for f in ph:
            d=math.cos(t)*nE + math.sin(t)*(math.cos(f)*e1+math.sin(f)*e2)
            b=np.dot(p_hat*r, d)
            disc=b*b-(r*r-RE*RE)
            if disc<0: disc=0
            sdist=-b-math.sqrt(disc)
            X=p_hat*r + sdist*d
            nX=X/RE
            cos_emit=np.dot(nX,-d)
            cos_surf=np.dot(surf_normal,d)
            if cos_surf<=0 or cos_emit<=0: continue
            dw=math.sin(t)*wt*(2*math.pi/nph)
            Fir+=cos_surf*dw/math.pi
            if lit:
                cz=np.dot(nX,sv)
                if cz>0:
                    alb+=cz*cos_surf*dw/math.pi
    return Fir, alb

def simulate(hp, ha, inc, raan_fn, attitude, N=180, nlam=12, argp=0.0):
    rp=RE+hp*1e3; ra=RE+ha*1e3; a=(rp+ra)/2; e=(ra-rp)/(ra+rp)
    out={k:0.0 for k in ['sun_side','sun_nose','sun_tail','alb_side','alb_nose','alb_tail','ir_side','ir_nose','ir_tail','space_side','space_nose','space_tail','ecl','beta']}
    cnt=0
    for lam in np.linspace(0,2*math.pi,nlam,endpoint=False):
        sv=sun_vec(lam); raan=raan_fn(lam)
        for M in np.linspace(0,2*math.pi,N,endpoint=False):
            E=kepler(M,e)
            nu=2*math.atan2(math.sqrt(1+e)*math.sin(E/2), math.sqrt(1-e)*math.cos(E/2))
            r=a*(1-e*math.cos(E))
            p=orb(inc,raan,argp+nu)
            gam=math.atan2(e*math.sin(nu),1+e*math.cos(nu))
            t=math.cos(gam)*orb(inc,raan,argp+nu+math.pi/2)+math.sin(gam)*p
            ps=np.dot(p,sv)
            lit=True
            if ps<0 and r*math.sqrt(max(1-ps*ps,0))<RE: lit=False
            if attitude=='nose-sun':
                ax=sv.copy()
            elif attitude=='along-track':
                ax=t.copy()
            tmp=np.array([0,0,1.0]) if abs(ax[2])<0.9 else np.array([1.0,0,0])
            b1=np.cross(ax,tmp); b1/=np.linalg.norm(b1); b2=np.cross(ax,b1)
            ss=sa=si=ssp=0.0
            for f in np.linspace(0,2*math.pi,12,endpoint=False):
                n=math.cos(f)*b1+math.sin(f)*b2
                if lit: ss+=S0*max(np.dot(n,sv),0)
                Fi,al=earth_disk(p,r,n,sv,lit)
                si+=Fi; sa+=al; ssp+=1-Fi
            ss/=12; sa/=12; si/=12; ssp/=12
            out['sun_side']+=ss; out['alb_side']+=ALB*S0*sa; out['ir_side']+=OLR*si; out['space_side']+=ssp
            for label,n in [('nose',ax),('tail',-ax)]:
                if lit: out['sun_'+label]+=S0*max(np.dot(n,sv),0)
                Fi,al=earth_disk(p,r,n,sv,lit)
                out['ir_'+label]+=OLR*Fi; out['alb_'+label]+=ALB*S0*al; out['space_'+label]+=1-Fi
            out['ecl']+= 0 if lit else 1
            cnt+=1
    for k in out: out[k]/=cnt
    return out

def raan_avg(lam): return lam
def dd_raan(lam):
    ra=math.atan2(math.sin(lam)*math.cos(EPS_S), math.cos(lam)); return ra+math.pi/2

if __name__=='__main__':
    inc_sso=sso_inc(RE+550e3)
    print('SSO inc', math.degrees(inc_sso))
    orbits=[
      ('LEO 350 i28.5',350,350,math.radians(28.5),raan_avg),
      ('DD-SSO 550',550,550,inc_sso,dd_raan),
      ('Ellip 250x2000',250,2000,math.radians(28.5),raan_avg),
      ('Ellip 250x5000',250,5000,math.radians(28.5),raan_avg),
      ('Ellip 250x10000',250,10000,math.radians(28.5),raan_avg),
      ('Ellip 250x36000',250,36000,math.radians(28.5),raan_avg),
      ('Circ 2000',2000,2000,math.radians(28.5),raan_avg),
    ]
    res={}
    for name,hp,ha,inc,rf in orbits:
        for att in ['nose-sun','along-track']:
            o=simulate(hp,ha,inc,rf,att)
            res[name+'|'+att]=o
            print(f"{name:16s} {att:11s} ecl={o['ecl']:.3f} | SIDE sun {o['sun_side']:6.1f} alb {o['alb_side']:5.1f} ir {o['ir_side']:5.1f} sp {o['space_side']:.3f} | NOSE sun {o['sun_nose']:6.1f} alb {o['alb_nose']:5.1f} ir {o['ir_nose']:5.1f} | TAIL sun {o['sun_tail']:5.1f} alb {o['alb_tail']:5.1f} ir {o['ir_tail']:5.1f}", flush=True)
    json.dump(res,open('/workspace/depot-scout2/thermal_orbits.json','w'),indent=1)
