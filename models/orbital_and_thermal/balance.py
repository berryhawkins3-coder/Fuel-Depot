import math
SIG=5.670374419e-8
D=9.0;L=60.0
A_side=math.pi*D*L; A_end=math.pi*(D/2)**2; A_wet=A_side+2*A_end
M=1.5e6; OF=3.6; hfg=(OF/(1+OF))*213e3+(1/(1+OF))*510e3
def boil(QkW):
    kgd=QkW*1e3*86400/hfg
    return kgd, 100*kgd/M

# LEO 350 nose-sun fluxes (orbit & year averaged), W/m2 incident
env = {
 'LEO 350 nose-sun': dict(side=(0.0,40.8,78.7), nose=(825.4,6.5,85.3), tail=(0.0,87.5,85.3)),
 'DD-SSO 550 nose-sun': dict(side=(0.0,12.4,77.8), nose=(1293.6,11.1,62.4), tail=(0.0,8.9,62.4)),
 'Ellip 250x2000 nose-sun': dict(side=(0.0,33.2,56.1), nose=(884.6,5.1,63.5), tail=(0.0,69.3,63.5)),
 'Ellip 250x5000 nose-sun': dict(side=(0.0,23.2,36.9), nose=(955.2,3.4,43.0), tail=(0.0,48.3,43.0)),
 'Ellip 250x10000 nose-sun': dict(side=(0.0,14.9,23.0), nose=(1054.8,2.2,27.2), tail=(0.0,31.0,27.2)),
 'Ellip 250x36000 nose-sun': dict(side=(0.0,4.3,6.4), nose=(1290.1,0.6,7.7), tail=(0.0,8.9,7.7)),
 'Circ 2000 nose-sun': dict(side=(0.0,19.4,38.8), nose=(1000.9,2.6,47.3), tail=(0.0,50.1,47.3)),
 'LEO 350 broadside(along-track)': dict(side=(160.7,45.9,86.7), nose=(278.7,37.9,71.4), tail=(278.7,37.9,71.4)),
}
areas={'side':A_side,'nose':A_end,'tail':A_end}

def bare_Q(e, alpha, eps, Tc=100):
    Q=0
    for k,(s,a,ir) in e.items():
        Q+=areas[k]*(alpha*(s+a)+eps*ir - eps*SIG*Tc**4)
    return Q/1e3

def skin_T(flux, alpha, eps):
    s,a,ir=flux
    q=alpha*(s+a)+eps*ir
    return (q/(eps*SIG))**0.25, q

print("BARE HULL check (absorbed environmental minus emission at 100 K), kW")
for al,ep in [(0.35,0.15),(0.42,0.20),(0.5,0.3)]:
    b=bare_Q(env['LEO 350 broadside(along-track)'],al,ep); n=bare_Q(env['LEO 350 nose-sun'],al,ep)
    print(f"  alpha={al} eps={ep}: broadside {b:.1f} kW ({boil(b)[1]:.2f}%/d), nose-sun {n:.1f} kW ({boil(n)[1]:.2f}%/d)")

coatings=[('Bare SS',0.40,0.20),('Z-93 white (BOL)',0.15,0.90),('Z-93 aged/EOL',0.20,0.90),
          ('Silvered Teflon 5 mil BOL',0.07,0.78),('OSR / Ag-FEP',0.08,0.80),
          ('Photonic RC film (97.3% R, 96.9% e)',0.027,0.969),('Nano PVDF-HFP (R>99%, e 86%)',0.01,0.86)]

# MLI model: area-weighted mean of outer-layer temps -> heat leak; calibrate to 1.40 kW for Z-93 nose-sun LEO
Tc=95.0
def mli_drive(e, alpha, eps, n=4.67):
    tot=0; Ts={}
    for k,fl in e.items():
        T,q=skin_T(fl,alpha,eps); Ts[k]=T
        tot+=areas[k]*max(T**n-Tc**n,0)
    return tot/A_wet, Ts

ref,_=mli_drive(env['LEO 350 nose-sun'],0.15,0.90)
C=1.40/ref
print("\nMLI+coating, calibrated: Z-93 nose-sun LEO = 1.40 kW")
print("orbit | coating | T_side | T_nose | T_tail | Q_kW | %/day | kg/day")
for oname in env:
    for cname,al,ep in coatings:
        if cname=='Bare SS': continue
        d,Ts=mli_drive(env[oname],al,ep)
        Q=C*d; kgd,pct=boil(Q)
        print(f"{oname:32s}| {cname:36s}| {Ts['side']:5.1f} | {Ts['nose']:5.1f} | {Ts['tail']:5.1f} | {Q:5.2f} | {pct:.4f} | {kgd:6.0f}")
# floors
print("\nSensitivity: with penetration/conduction floor (kW) not affected by skin temp")
for floor in [0.3,0.6]:
    d0,_=mli_drive(env['LEO 350 nose-sun'],0.15,0.90)
    C2=(1.40-floor)/d0
    for cname,al,ep in coatings[3:]:
        d,_=mli_drive(env['LEO 350 nose-sun'],al,ep)
        print(f"  floor {floor} kW, {cname}: Q={floor+C2*d:.2f} kW")
