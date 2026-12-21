import math
MU=3.986004418e14; RE=6371e3; G0=9.80665
def vc(r): return math.sqrt(MU/r)
def hohmann_from_200(h):
    r1=RE+200e3; r2=RE+h*1e3; a=(r1+r2)/2
    dv1=math.sqrt(MU*(2/r1-1/a))-vc(r1)
    dv2=vc(r2)-math.sqrt(MU*(2/r2-1/a))
    return dv1,dv2
print("From 200 km parking orbit:")
dv1,dv2=hohmann_from_200(350)
base=dv1+dv2
print(f"  to 350 circ: dv1 {dv1:.0f} dv2 {dv2:.0f} total {base:.0f}")
cases={}
for h in [350,550,2000]:
    a1,a2=hohmann_from_200(h); cases[f'circ {h}']=a1+a2
for ha in [2000,5000,10000,36000]:
    r1=RE+200e3; rp=RE+250e3; ra=RE+ha*1e3
    # transfer from 200 circ to ellipse with perigee 250 and apogee ha: do a burn at 200 to raise apogee to ha, then burn at apogee to raise perigee to 250
    a=(r1+ra)/2
    dv1=math.sqrt(MU*(2/r1-1/a))-vc(r1)
    # at apogee of that transfer, speed
    v_a1=math.sqrt(MU*(2/ra-1/a))
    a2=(rp+ra)/2
    v_a2=math.sqrt(MU*(2/ra-1/a2))
    dv2=v_a2-v_a1
    cases[f'ellip 250x{ha}']=dv1+dv2
    # alternatively single burn at 200 km to enter ellipse? perigee would be 200
for k,v in cases.items():
    print(f"  {k}: total dv from 200 km parking = {v:.0f} m/s; penalty vs 350 circ = {v-base:+.0f} m/s")

# tanker payload model
mdry=120e3; mprop=1500e3; isp=370; ve=isp*G0
# calibrate dv_ship so baseline delivered ~150 t? use delivered
# assume ship contributes dv_ship from staging. baseline 6600 -> 142.8 t
dv_ship=6600
def delivered(extra):
    return m0*math.exp(-(dv_ship+extra)/ve)-mdry
m0=mdry+mprop
b=delivered(0)
print(f"\nBaseline delivered {b/1e3:.1f} t")

hfg=(3.6/4.6)*213e3+(1/4.6)*510e3
def kgday(Q): return Q*1e3*86400/hfg
Q={'LEO':1.40,'DDSSO':1.32,'e2000':0.98,'e5000':0.63,'e10000':0.40,'e36000':0.17,'c2000':0.66}
pen={'LEO':0,'DDSSO':465*(math.cos(math.radians(28.5))-math.cos(math.radians(97.58))),
 'e2000':cases['ellip 250x2000']-base,'e5000':cases['ellip 250x5000']-base,'e10000':cases['ellip 250x10000']-base,'e36000':cases['ellip 250x36000']-base,'c2000':cases['circ 2000']-base}
# SSO altitude penalty small; ignore
print("\ncase | dv penalty | delivered/tanker | loss % | boil kg/day | saved kg/day vs LEO | tankers to deliver 1500 t | extra tanker flights | days of boiloff saved to repay extra (vs LEO MLI)")
for k in ['LEO','DDSSO','e2000','e5000','e10000','e36000','c2000']:
    d=delivered(pen[k]); loss=100*(1-d/b)
    bd=kgday(Q[k]); saved=kgday(Q['LEO'])-bd
    n=1500e3/d; n0=1500e3/b
    extra_prop=(n-n0)*d  # propellant shortfall? better: extra flights
    print(f"{k:7s} | {pen[k]:6.0f} | {d/1e3:6.1f} | {loss:5.1f} | {bd:6.0f} | {saved:6.0f} | {n:5.2f} | {n-n0:+5.2f}")

# Campaign economics: fill 1500 t then hold T days.
print("\nTotal propellant that must be delivered by tankers = depot load + boiloff during campaign; compare cumulative.")
print("Assume fill campaign duration proportional to tanker count, 6 days cadence, boil-off during fill ~ half average... simplified: storage dwell after fill.")
for T in [30,90,180,365]:
    print(f"-- dwell {T} d after fill")
    for k in ['LEO','DDSSO','e2000','e5000','e10000','e36000','c2000']:
        d=delivered(pen[k])
        need=1500e3+kgday(Q[k])*T*0.5  # boiloff during storage; fill losses ignored
        n=need/d
        print(f"   {k:7s}: tanker flights {n:5.2f}")
