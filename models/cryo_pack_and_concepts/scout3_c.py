import math
SIG=5.670374419e-8; G0=9.80665
OF=3.6
hfg=(OF*213e3+510e3)/(OF+1)
M=1500e3
kgday=lambda Q: Q*86400/hfg
X=3.50*M/5.5e3
mlox=M*OF/(1+OF); mch4=M/(1+OF)
print("=== 1d. CRYO-PACK done right: depot stores heat as SENSIBLE WARMING (subcooled / pressure-rise), pack re-cools on visit ===")
# thermal capacity per K of bulk propellant
C=mlox*1700+mch4*3480
print("  bulk heat capacity %.2f GJ/K -> %.1f K/day warming at 1.4 kW; %.1f K over 30 d unattended"%(C/1e9, 1.4e3*86400/C, 30*1.4e3*86400/C))
# pack sized to remove average leak + its own duty: while docked fraction d, lift = Q/d
mcp_base=3350
for T in [90,180]:
  for N in [1,2,5,10,20]:
    gap = 0 if N==1 else T/N*0 + (N-1)*7 + 1*(N>1)  # visit each depot every ~7N days? use cycle = N*7 days, visit 7-1 days
    cyc=N*7.0
    duty=1.0 if N==1 else (7.0-1.0)/7.0
    dT=1.4e3*(cyc-duty*cyc)/C if N>1 else 0
    # pack lift oversized by 1/duty; mass of coolers/radiators/solar ~ scales with lift; bus fixed
    fixed=1200+400+350
    scal=mcp_base-fixed
    hw=(fixed+scal/duty)/N + 150
    print("  T=%3d N=%2d duty=%.2f temp swing between visits=%.2f K  HW/depot=%.2f t  -> $%.2f/kg (no propellant lost)"%(T,N,duty,dT,hw/1e3,hw*X/M))
print("  permanent ZBO extra 3.0 t -> $%.2f/kg"%(3e3*X/M))

print("\n=== 2b. composition: can boil-off gas be burned directly? ===")
# If heat leak partitions by area. LOX tank larger.
# boil-off mass ratio if heat split proportional to... assume boil-off composition = stored ratio -> mixture combustible. If vent from one tank only, pure.
print("  stoich O/F by mass = 3.99; depot stored O/F=3.6 -> near-stoich mixture if both tanks' boil-off combined")
# sensible heat recovery: cold vapor heated to 300 K before engine
# O2 cp ~0.92 kJ/kgK, CH4 ~2.2
cp_mix=(OF*920+2200)/(OF+1)
for T0 in [90,112]:
  print("  sensible heat cold vapor %dK->300K: %.0f kJ/kg (could precool nothing; small vs 10.9 MJ/kg)"%(T0,cp_mix*(300-T0)/1e3))
# Methalox ICE heritage: none flown. Methane gensets terrestrial exist (gas engines ~35-45% but large).

# Does APU beat solar ZBO? Solar ZBO loses 0 propellant but adds ~3 t. APU loses propellant.
print("\n  APU vs solar ZBO over dwell T (ICE 30%, flight COP): APU consumes 275 kg/d")
for T in [30,90,180,365]:
    apu=275*T
    for c in [200,1000]:
        pass
    hw_apu=1.6e3  # coolers + APU + small radiator share, no solar/batteries; estimate
    hw_sol=3.0e3
    s="   T=%3d: APU propellant %.1f t"%(T,apu/1e3)
    for c in [200,1000]:
        s+=" | APU $%.2f vs solar-ZBO $%.2f @$%d"%((hw_apu*X+apu*c)/M, hw_sol*X/M, c)
    print(s)

print("\n=== 4. SUPER-DEPOT / SUPER HEAVY SSTO ===")
rho=(1)/((OF/(1+OF))/1141+(1/(1+OF))/423)
print("  bulk methalox density %.0f kg/m3"%rho)
D=9.0
def area(D,L): return math.pi*D*L+2*math.pi*(D/2)**2
# tank lengths
for name,m,Dt in [("V3 depot 1500 t",1500e3,9),("Super Heavy depot 3650 t",3650e3,9),("18 m depot 12000 t",12000e3,18)]:
    V=m/rho
    Lt=V/(math.pi*(Dt/2)**2)
    A=area(Dt,Lt+Dt)  # add dome/ends approx
    print("  %-26s V=%6.0f m3 tank cyl length=%5.1f m, A~%5.0f m2, A/V=%.3f 1/m"%(name,V,Lt,A,A/V))
# boiloff fraction scales with q*A/(m*hfg). Use same q_mli per m2.
ref=None
for name,m,Dt in [("V3 depot 1500 t",1500e3,9),("Super Heavy depot 3650 t",3650e3,9),("18 m depot",None,18)]:
    pass
V=1500e3/rho; A1=area(9,V/(math.pi*4.5**2)+9)
V2=3650e3/rho; A2=area(9,V2/(math.pi*4.5**2)+9)
q=1.4e3/A1
for name,m,A in [("V3 depot",1500e3,A1),("SH depot",3650e3,A2)]:
    Q=q*A
    print("  %s: Q=%.2f kW, boil-off %.0f kg/d = %.4f %%/d"%(name,Q/1e3,kgday(Q),100*kgday(Q)/m))
print("  fractional improvement SH vs V3: %.2fx"%((kgday(q*A1)/1500e3)/(kgday(q*A2)/3650e3)))
# 18 m: capacity if same length as SH tanks
Lsh=V2/(math.pi*4.5**2)
V18=math.pi*9**2*Lsh; m18=V18*rho; A18=area(18,Lsh+18)
print("  18 m dia same tank length %.1f m: %.0f t, A %.0f m2, %%/d %.4f, improvement vs V3 %.2fx"%(Lsh,m18/1e3,A18,100*kgday(q*A18)/m18,(kgday(q*A1)/1500e3)/(kgday(q*A18)/m18)))

# SSTO rocket equation
print("\n  Super Heavy SSTO check (Block 3: prop 3650 t; dry mass not published for B3; Block 2 empty 275 t)")
dv_req=9400  # m/s LEO incl losses, typical
for isp in [330,345,350]:
  ve=isp*G0
  for dry in [200e3,250e3,275e3,300e3]:
    m0=dry+3650e3
    dv=ve*math.log(m0/dry)
    # payload: find mp such that dv_req
    # ve*ln((dry+prop+mp?)/ (dry+mp)) = dv_req ; arrives with mp payload, prop all burned -> mf=dry+mp
    # (dry+3650e3+mp)/(dry+mp) = exp(dv_req/ve)
    rr=math.exp(dv_req/ve)
    mp=(3650e3 - dry*(rr-1))/(rr-1)
    print("   Isp %d s, dry %.0f t: ideal dv if empty final = %.0f m/s; payload to LEO (dv 9.4 km/s) = %.0f t"%(isp,dry/1e3,dv,mp/1e3))
# remove engines: 33 Raptors. assume 1.6 t each R2, R3 lighter ~1.5?
print("  If expend all but 3-6 engines: save ~(27-30)*1.5 t = 40-45 t dry, plus grid fins/catch fittings/booster shielding")
