import math
import numpy as np

MU=3.986004418e14; RE=6371e3; J2=1.08263e-3; S0=1361.0; SIG=5.670374419e-8; G0=9.80665
D=9.0; L=60.0
A_side=math.pi*D*L; A_end=math.pi*(D/2)**2; A_wet=A_side+2*A_end
A_proj_side=D*L
M_prop=1.5e6; OF=3.6
hfg=(OF/(1+OF))*213e3+(1/(1+OF))*510e3
ALB=0.30; OLR=237.0
print(f"A_wet={A_wet:.1f} m2, hfg_eff={hfg/1e3:.1f} kJ/kg")

def sun_vec(lam, eps=math.radians(23.44)):
    return np.array([math.cos(lam), math.sin(lam)*math.cos(eps), math.sin(lam)*math.sin(eps)])

def elements_circular(h, inc, raan):
    return (RE+h, 0.0, inc, raan)

def propagate_dir(inc, raan, u):
    # position unit vector
    ci,si=math.cos(inc),math.sin(inc); cO,sO=math.cos(raan),math.sin(raan)
    cu,su=math.cos(u),math.sin(u)
    return np.array([cO*cu - sO*su*ci, sO*cu + cO*su*ci, su*si])

def sso_inc(a):
    n=math.sqrt(MU/a**3)
    target=2*math.pi/(365.2422*86400)
    cosi=-target/(1.5*n*J2*(RE/a)**2)
    return math.acos(cosi)

def kepler(M,e):
    E=M
    for _ in range(50):
        E=E-(E-e*math.sin(E)-M)/(1-e*math.cos(E))
    return E

def simulate(hp_km, ha_km, inc, raan, lam, N=720, argp=0.0):
    rp=RE+hp_km*1e3; ra=RE+ha_km*1e3
    a=(rp+ra)/2; e=(ra-rp)/(ra+rp)
    sv=sun_vec(lam)
    # orbit normal
    nrm=np.cross(propagate_dir(inc,raan,0),propagate_dir(inc,raan,math.pi/2))
    beta=math.asin(np.dot(nrm,sv))
    acc=dict(sun_side=0,sun_end=0,alb_side=0,alb_end=0,ir_side=0,ir_end=0,ecl=0,alt=0,F=0)
    Ms=np.linspace(0,2*math.pi,N,endpoint=False)
    for M in Ms:
        E=kepler(M,e)
        nu=2*math.atan2(math.sqrt(1+e)*math.sin(E/2), math.sqrt(1-e)*math.cos(E/2))
        r=a*(1-e*math.cos(E))
        p=propagate_dir(inc,raan,argp+nu)
        # sunlight: cylindrical shadow approx
        ps=np.dot(p,sv)
        lit = not (ps<0 and r*math.sqrt(max(1-ps*ps,0))<RE/1e0 and False)
        # proper: in shadow if p.s<0 and distance from earth-sun axis < RE
        if ps<0:
            dist=r*math.sqrt(max(1-ps*ps,0.0))
            lit = dist>RE
        acc['ecl']+= 0 if lit else 1
        acc['alt']+=(r-RE)/1e3
        k=RE/r; rho=math.asin(k)
        F_side=(rho+k*math.sqrt(1-k*k))/math.pi
        F_nad=k*k
        F_zen=0.0
        F_ends=0.5*(F_nad+F_zen)
        acc['F']+=F_side
        # Earth IR (W per m2 of that surface)
        acc['ir_side']+=OLR*F_side; acc['ir_end']+=OLR*F_ends
        if lit:
            # solar projected on side of cylinder: axis along-track; flux = S0*|s_perp to axis|
            t=propagate_dir(inc,raan,argp+nu+math.pi/2)  # along-track direction (approx for ellipse ok-ish)
            # exact tangent for ellipse differs slightly; use velocity direction
            # velocity dir
            gam = math.atan2(e*math.sin(nu), 1+e*math.cos(nu))
            t = math.cos(gam)*propagate_dir(inc,raan,argp+nu+math.pi/2) + math.sin(gam)*p
            st=np.dot(sv,t)
            acc['sun_side']+=S0*math.sqrt(max(1-st*st,0))/math.pi   # avg over barrel circumference
            acc['sun_end']+=S0*(abs(st)+abs(np.dot(sv,nrm)))/2
            # albedo
            cz=np.dot(p,sv)
            if cz>0:
                alb=ALB*S0*cz
                acc['alb_side']+=alb*F_side; acc['alb_end']+=alb*F_ends
    for kk in acc: acc[kk]/=N
    acc['beta_deg']=math.degrees(beta); acc['e']=e
    T=2*math.pi*math.sqrt(a**3/MU)/60
    acc['period_min']=T
    return acc

def year_avg(hp,ha,inc,raan_fn, nlam=24, **kw):
    outs=[]
    for lam in np.linspace(0,2*math.pi,nlam,endpoint=False):
        outs.append(simulate(hp,ha,inc,raan_fn(lam),lam,**kw))
    res={k:float(np.mean([o[k] for o in outs])) for k in outs[0]}
    res['beta_min']=min(o['beta_deg'] for o in outs); res['beta_max']=max(o['beta_deg'] for o in outs)
    return res

# RAAN rules
def leo_avg_raan(inc):
    return lambda lam: lam  # vary relative RAAN over year -> average over sun-relative RAAN

def dd_sso_raan(lam):
    # dawn-dusk: orbit plane contains? terminator plane. RAAN = sun RA + 90deg
    ra_sun=math.atan2(math.sin(lam)*math.cos(math.radians(23.44)), math.cos(lam))
    return ra_sun+math.pi/2

cases={}
h_sso=550
inc_sso=sso_inc(RE+h_sso*1e3)
print(f"SSO inclination at {h_sso} km: {math.degrees(inc_sso):.2f} deg; at 350 km: {math.degrees(sso_inc(RE+350e3)):.2f}")
cases['LEO 350 km, i=28.5 (year avg)']=year_avg(350,350,math.radians(28.5),leo_avg_raan(0))
cases['LEO 350 km, i=53 (year avg)']=year_avg(350,350,math.radians(53),leo_avg_raan(0))
cases[f'Dawn-dusk SSO {h_sso} km (year avg)']=year_avg(h_sso,h_sso,inc_sso,dd_sso_raan)
cases['Dawn-dusk SSO 350 km (year avg)']=year_avg(350,350,sso_inc(RE+350e3),dd_sso_raan)
# noon-midnight SSO for contrast
cases['Circular 2000 km i=28.5 (year avg)']=year_avg(2000,2000,math.radians(28.5),leo_avg_raan(0))
for ha in [2000,5000,10000,20000,36000]:
    cases[f'Elliptical 250x{ha} km i=28.5 (year avg)']=year_avg(250,ha,math.radians(28.5),leo_avg_raan(0),argp=0)

print("\nOrbit | period min | beta range | eclipse frac | mean alt | F_side | side: sun | alb | IR  || end-avg: sun | alb | IR")
for name,c in cases.items():
    print(f"{name:42s}| {c['period_min']:6.1f} | {c['beta_min']:6.1f}..{c['beta_max']:5.1f} | {c['ecl']:.3f} | {c['alt']:7.0f} | {c['F']:.3f} | {c['sun_side']:6.1f} | {c['alb_side']:5.1f} | {c['ir_side']:5.1f} || {c['sun_end']:6.1f} | {c['alb_end']:5.1f} | {c['ir_end']:5.1f}")
import json
json.dump(cases,open('/workspace/depot-scout2/orbits.json','w'),indent=1)
