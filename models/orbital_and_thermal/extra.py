import math, numpy as np
MU=3.986004418e14; RE=6371e3
def kepler(M,e):
    E=M
    for _ in range(60): E=E-(E-e*math.sin(E)-M)/(1-e*math.cos(E))
    return E
for ha in [2000,5000,10000,36000]:
    rp=RE+250e3; ra=RE+ha*1e3; a=(rp+ra)/2; e=(ra-rp)/(ra+rp)
    alts=[]
    for M in np.linspace(0,2*math.pi,20000,endpoint=False):
        E=kepler(M,e); alts.append((a*(1-e*math.cos(E))-RE)/1e3)
    alts=np.array(alts)
    print(f"250x{ha}: time fraction above 2000 km = {np.mean(alts>2000):.2f}, above half apogee = {np.mean(alts>ha/2):.2f}, median alt {np.median(alts):.0f} km")

# selective reflector bound
SIG=5.670374419e-8
# Planck fraction
def planck_frac(lamT):
    # fraction of blackbody exitance below lambda*T (um*K)
    x=14388.0/lamT
    s=0
    for n in range(1,200):
        s+=(math.exp(-n*x)/n)*(x**3+3*x*x/n+6*x/n**2+6/n**3)
    return 15/math.pi**4*s
for T in [150,180,200,220]:
    f8=planck_frac(8*T); f13=planck_frac(13*T)
    print(f"T={T} K: fraction of emission below 8 um = {f8:.3f}, below 13 um = {f13:.3f}, within 8-13 um = {f13-f8:.3f}, above 13 um = {1-f13:.3f}")

# Attached boom sunshade nose: nose-to-sun depot, shade diameter >9 m at distance d
# already nose sees sun; shading nose reduces nose solar.
# Compute Q if nose solar removed, using previous model
D=9;L=60;A_side=math.pi*D*L;A_end=math.pi*(D/2)**2;A_wet=A_side+2*A_end
Tc=95
side=(0.0,40.8,78.7); nose=(825.4,6.5,85.3); tail=(0.0,87.5,85.3)
def T(fl,al,ep):
    s,a,ir=fl
    return ((al*(s+a)+ep*(ir))/(ep*SIG))**0.25
def drive(ts):
    return (A_side*max(ts[0]**4.67-Tc**4.67,0)+A_end*max(ts[1]**4.67-Tc**4.67,0)+A_end*max(ts[2]**4.67-Tc**4.67,0))/A_wet
base=drive((T(side,.15,.9),T(nose,.15,.9),T(tail,.15,.9))); C=1.4/base
nose_shaded=(0.0,6.5,85.3)
q=C*drive((T(side,.15,.9),T(nose_shaded,.15,.9),T(tail,.15,.9)))
print(f"\nAttached nose sunshade (blocks nose solar only): Q={q:.2f} kW ({100*(q/1.4-1):+.1f}%)")
# photonic + nose shade
q2=C*drive((T(side,.027,.969),T((0,6.5,85.3),.027,.969),T(tail,.027,.969)))
print(f"Photonic coating + nose shade: Q={q2:.2f} kW")
# nose shade area
for d in [5,10,20]:
    add=2*d*math.tan(math.radians(0.2665))
    Ds=9+add+1
    print(f"  shade at {d} m: diameter {Ds:.1f} m, area {math.pi*(Ds/2)**2:.0f} m2")
