import math
SIG=5.670374419e-8; G0=9.80665; MU=3.986004418e14; RE=6371e3
OF=3.6
hfg=(OF*213e3+510e3)/(OF+1)
M=1500e3
kgday=lambda Q: Q*86400/hfg
X=3.50*M/5.5e3
mcp=3350.0
print("=== 1b. CRYO-PACK, PARALLEL depots: duty <= 1/N ===")
for T in [30,90,180]:
  passive=kgday(1.4e3)*T
  for N in [1,2,3,5,10]:
    hop_frac = 0.0 if N==1 else 1.0/ (T/N)   # 1 day hop per visit, visit length T/N per cycle T
    duty=max(0.0,(1.0/N)*(1-hop_frac))
    # oversize lift by 1/duty to re-subcool during visit -> mass scales ~ with lift (coolers, radiators, power)
    over=1/duty if duty>0 else float('inf')
    residual=passive*(1-duty)
    hw=mcp*over/N + 150
    s="  T=%3d N=%2d duty=%.2f oversize=%.1fx residual=%5.1f t HW/depot=%5.2f t"%(T,N,duty,over,residual/1e3,hw/1e3)
    for c in [200,1000]: s+=" | $%.2f/kg @$%d"%((hw*X+residual*c)/M,c)
    print(s)
  print("  T=%3d permanent ZBO extra: $%.2f/kg (excl. MLI); MLI-only: $%.2f-$%.2f/kg"%(T,3.0e3*X/M,passive*200/M,passive*1000/M))

print("\n=== 1c. SERIAL service where depots/ships are staggered: duty ~0.86 ===")

print("\n=== SUBCOOLING + ROTATING CRYO-PACK synergy ===")
# If loaded subcooled, no boil-off until sensible capacity used. Cryo-pack only needed to restore subcooling periodically.
mlox=M*OF/(1+OF); mch4=M/(1+OF)
E10=mlox*1700*10+mch4*3480*10
print("  10 K subcool buffer %.1f GJ = %.0f days at 1.4 kW"%(E10/1e9,E10/(1.4e3*86400)))
# tanker delivery: tankers already load subcooled on ground. In orbit, heat leak on tanker.

print("\n=== 2. METHALOX-POWERED CRYOCOOLER ===")
LHV=50.0e6
for of in [3.99,3.6]: print("  O/F %.2f: %.2f MJ per kg methalox"%(of,LHV/(1+of)/1e6))
emix=LHV/4.6
print("  literal brief check 11 MJ*0.30*0.135 = %.3f MJ vs hfg %.3f MJ, ratio %.2f"%(11*0.3*0.135,hfg/1e6,11e6*0.3*0.135/hfg))
cops={"flight-predicted COP 0.135":0.135,"EM-measured COP %.3f"%(112/1683):112/1683}
for conv,eta in [("ICE shaft 30%",0.30),("ICE shaft 25%",0.25),("micro-turbine 20%",0.20),("SOFC ~50% elec",0.50),("ideal ICE 40%",0.40)]:
  for cn,cop in cops.items():
    Rr=emix*eta*cop/hfg
    print("   %-18s %-28s removed %.3f MJ/kg burned; ratio %.2f; ZBO burn / passive boil-off = %.2f"%(conv,cn,emix*eta*cop/1e6,Rr,1/Rr))
# composition: heat leak split between tanks roughly by area; each tank's boil-off is pure.
# LOX hfg 213, CH4 510. If burn boil-off, need O/F 3.6 -> mass ratio.
# Suppose total leak Q. If each kg of mixture boiled requires hfg.
boil=kgday(1.4e3)
print("  MLI passive boil-off %.0f kg/d (%.1f%%/d)"%(boil,100*boil/M))
for nm,eta,cop in [("ICE30/flight",0.30,0.135),("ICE25/EM",0.25,112/1683),("SOFC50/flight",0.50,0.135),("ICE30/EM",0.30,112/1683)]:
    Rr=emix*eta*cop/hfg
    cons=boil/Rr
    print("   %-14s ZBO consumption %.0f kg/d vs passive %.0f kg/d; saves %.0f kg/d (%.0f%%)"%(nm,cons,boil,boil-cons,100*(1-cons/boil)))
    for T in [90,180]:
        sv=(boil-cons)*T
        print("        %d d saved %.1f t = $%.2f-$%.2f/kg of stored"%(T,sv/1e3,sv*200/M,sv*1000/M))
for sp,eta in [(7.4,0.30),(15.0,0.25)]:
    P=1.4e3*sp
    print("  power for 1.4 kW lift at %.1f W/W: %.1f kW; methalox burn %.1f kg/day"%(sp,P/1e3,P/(emix*eta)*86400))
# Compare bare depot (139 kW) where boil-off is large: APU consumption
boilb=kgday(139e3)
Rr=emix*0.3*0.135/hfg
print("  On BARE depot 139 kW: passive %.1f t/d; APU-ZBO would burn %.1f t/d -> still huge; needs MLI first"%(boilb/1e3,boilb/Rr/1e3))
# Heat rejection of APU: waste heat of engine ~ (1-eta) plus exhaust. Exhaust is dumped overboard (good). Radiator still needed for cryocooler.
# Mass: ICE ~? 10 kW genset ~ 100-200 kg; plus cryocooler 1 t; radiators. No solar.
# Also ullage/autogenous gas: depots already vent? 
print("  Exhaust: combustion products CO2+H2O; H2O/CO2 can freeze on cold surfaces if plume impinges -> plume must be directed away")

print("\n=== 3. POWER BEAMING ===")
for sp in [7.4,15.0]:
  Pn=1.5e3*sp
  print("  need %.1f kW_e at depot (%.1f W/W)"%(Pn/1e3,sp))
  eta_laser=0.45; eta_trans=0.85; eta_recv=0.50; eta_pv=0.30
  e2e=eta_pv*eta_laser*eta_trans*eta_recv
  print("   solar->depot electric via laser: %.1f%% vs onboard PV %.0f%%; collector area ratio %.1fx"%(100*e2e,100*eta_pv,eta_pv/e2e))
  # Star Catcher concentrator: sunlight concentrated directly -> skip PV on transmitter? still conversion
  # power satellite solar area
  Ps_solar=Pn/e2e
  print("   power-sat solar collection needed: %.0f kW = %.0f m2 at 1361 W/m2"%(Ps_solar/1e3,Ps_solar/1361))
  print("   onboard array: %.0f m2 peak (sun-tracking) ; with eclipse+battery duty ~%.0f m2"%(Pn/(1361*eta_pv*0.85), Pn/(1361*eta_pv*0.85*0.6)))
# geometry: LEO-LEO visibility
# contact between two sats in LEO limited by horizon: max separation sqrt(2*Re*h)*2
h=350e3
hor=math.sqrt((RE+h)**2-RE**2)
print("  horizon distance from 350 km: %.0f km; two LEO sats mutually visible up to ~%.0f km apart"%(hor/1e3,2*hor/1e3))
# orbital period 92 min; relative motion: different planes -> passes minutes long
print("  battery for eclipse: %.0f kg"%(1.5e3*7.4*0.6/150))
