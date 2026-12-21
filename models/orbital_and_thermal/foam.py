import math
D=9;L=60;R=4.5
A_side=math.pi*D*L; A_end=math.pi*R*R; A_wet=A_side+2*A_end
M=1.5e6; hfg=(3.6/4.6)*213e3+0.2174*510e3
# skin temps LEO nose-sun Z-93: side 197, nose 251, tail 205
Ts={'side':197.1,'nose':250.7,'tail':204.9}
Tc=95
areas={'side':A_side,'nose':A_end,'tail':A_end}
print("Foam/aerogel conduction-only heat leak (outer surface at radiative-equilibrium temp of Z-93 skin)")
for name,k,rho in [('SOFI polyurethane foam',0.022,40),('aerogel blanket ambient-pressure k',0.015,150),('aerogel blanket in vacuum k',0.006,150),('advanced aerogel vacuum',0.004,100)]:
    for t_mm in [10,25,50]:
        t=t_mm/1000
        Q=sum(areas[s]*k*(Ts[s]-Tc)/t for s in areas)/1e3
        mass=A_wet*t*rho/1e3
        kgd=Q*1e3*86400/hfg
        print(f"  {name:36s} {t_mm:3d} mm: Q={Q:7.1f} kW ({100*kgd/M:6.3f}%/d, {kgd:7.0f} kg/d) | mass={mass:5.1f} t | vs MLI 1.40 kW: {Q/1.4:5.1f}x")
# ascent role: ground hold heat leak is different. Also MLI mass 2.5 t
print("\nReference: 50-layer MLI 1.40 kW, 2.5 t")
# If foam is used only as outer protective layer over MLI, negligible thermal role.
# Kirchhoff check for selective Earth-IR reflector
print("\nSelective surface thought experiment: reflect Earth IR band (low eps there) vs broadband high-e")
