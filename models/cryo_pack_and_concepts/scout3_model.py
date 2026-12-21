import math
SIG=5.670374419e-8; G0=9.80665; MU=3.986004418e14; RE=6371e3
OF=3.6
hlox,hch4=213e3,510e3
hfg=(OF*hlox+hch4)/(OF+1)
M=1500e3
def kgday(Q): return Q*86400/hfg
def pctday(Q,m=M): return 100*kgday(Q)/m
print("h_fg_eff = %.1f kJ/kg"%(hfg/1e3))
for Q in [139e3,1.40e3]: print("  Q=%.2f kW -> %.0f kg/d, %.4f %%/d"%(Q/1e3,kgday(Q),pctday(Q)))

print("\n=== 1. CRYO-PACK ===")
Qcool=1.5e3
for name,sp in [("flight predicted 7.4 W/W",7.4),("EM measured 15.0 W/W",1683/112)]:
    P=Qcool*sp
    A_avg=P/(1361*0.30*0.8*0.60*0.85)
    print("%s: P_cryo=%.2f kW_e; array for continuous incl eclipse: %.0f m^2"%(name,P/1e3,A_avg))
P=Qcool*7.4
qr=0.85*SIG*300**4*2-100
print("radiator areal rejection %.0f W/m2 -> %.0f m^2 for %.1f kW"%(qr,(P+Qcool)/qr,(P+Qcool)/1e3))
Ppk=P/(0.60*0.85)
masses={"cryocoolers (10x170 W TMU @79 kg + integration x1.3)":10*79*1.3,
 "radiators @6 kg/m2":(P+Qcool)/qr*6,
 "solar @10 kg/kW peak (%.1f kW peak)"% (Ppk/1e3):Ppk/1e3*10,
 "batteries eclipse 0.6 h @150 Wh/kg usable":P*0.6/150,
 "cryo fluid loop + QD couplings + pumps":350,
 "bus/structure/docking/avionics":1200,
 "argon Hall thrusters + PPU + tanks":400}
for k,v in masses.items(): print("   %-58s %6.0f kg"%(k,v))
mcp=sum(masses.values()); print("   Cryo-Pack dry mass ~ %.1f t"%(mcp/1e3))

def hop_dv(days,dphi=math.pi):
    n=math.sqrt(MU/(RE+350e3)**3); a=RE+350e3
    da=dphi/(1.5*n*days*86400)*a
    v=math.sqrt(MU/a)
    return v*da/a
for d in [1,3,7]: print("   hop dv for 180 deg rephase in %d d: %.2f m/s (%.1f kg argon at Isp 2000 s, 6 t tug)"%(d,hop_dv(d), 6000*hop_dv(d)/(2000*G0)))

X=3.50*M/5.5e3
print("   implied all-in $/kg of thermal hardware (built+launched) from baseline $3.50/kg & 5.5 t: $%.0f/kg"%X)
perm_extra=3.0e3
print("\n  Fleet amortization (rotation: each depot visited every N*7 d, 1 d hop)")
for T in [30,90,180]:
  passive_loss=kgday(1.4e3)*T
  for N in [1,2,5,10,20]:
    cyc=N*7.0; duty=max(0,(cyc/N - 1.0))/(cyc/N)
    residual=passive_loss*(1-duty)
    hw=(mcp/duty)/N + 150
    cost_hw=hw*X
    s="   T=%3d d N=%2d: duty=%.2f, residual loss=%5.2f t, HW/depot=%4.2f t"%(T,N,duty,residual/1e3,hw/1e3)
    for cdel in [200,1000]:
        s+=" | $%.2f/kg @ $%d/kg delivered"%((cost_hw+residual*cdel)/M,cdel)
    print(s)
  s="   T=%3d d permanent ZBO (extra 3.0 t): $%.2f/kg || MLI-only loss %.1f t: $%.2f-$%.2f/kg ; MLI 2.5 t = $%.2f/kg"%(T,perm_extra*X/M,passive_loss/1e3,passive_loss*200/M,passive_loss*1000/M,2.5e3*X/M)
  print(s)

print("\n  Subcooling thermal battery (load propellant subcooled, passive MLI)")
cplox,cpch4=1700,3480
mlox=M*OF/(1+OF); mch4=M/(1+OF)
for dTl,dTc in [(10,10),(20,15),(35,20)]:
    E=mlox*cplox*dTl+mch4*cpch4*dTc
    days=E/(1.4e3*86400)
    print("   subcool LOX %.0f K, CH4 %.0f K: %.1f GJ stored -> %.0f days before saturation at 1.4 kW"%(dTl,dTc,E/1e9,days))
print("   LOX freezing point 54.4 K, NBP 90.2 K; CH4 freezing 90.7 K, NBP 111.7 K")

print("\n  Dry thermal interface check")
for hc,A in [(1000,0.5),(3000,0.5),(10000,1.0)]:
    print("   contact conductance %d W/m2K, area %.1f m2: dT for 1.5 kW = %.1f K"%(hc,A,1500/(hc*A)))
