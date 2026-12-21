import math
SIG=5.670374419e-8; G0=9.80665
OF=3.6
hfg=(OF*213e3+510e3)/(OF+1)
M=1500e3
X=3.50*M/5.5e3
mlox=M*OF/(1+OF); mch4=M/(1+OF)
C=mlox*1677+mch4*3480
print("bulk heat capacity %.2f GJ/K; warming %.4f K/day at 1.4 kW"%(C/1e9,1.4e3*86400/C))
for gap in [7,14,30,60,90]:
    print("  unattended %2d d: warm %.2f K; heat accumulated %.1f GJ"%(gap,gap*1.4e3*86400/C,gap*1.4e3*86400/1e9))
print("\nSubcooling buffer from SpaceX ground practice: LOX ~67 K (NBP 90.2, freeze 54.4); assume CH4 subcooled ~10 K (freeze 90.7, NBP 111.7)")
for dl,dc,lab in [(23,10,"LOX 67K, CH4 -10K"),(23,15,"LOX 67K, CH4 -15K"),(10,10,"both -10K")]:
    E=mlox*1677*dl+mch4*3480*dc
    print("  %s: %.1f GJ = %.0f days of 1.4 kW leak before saturation"%(lab,E/1e9,E/(1.4e3*86400)))
# stratification caveat: heat enters at wall -> boundary layer; without mixing local saturation at wall.
print("  caveat: needs mixing (pumps/jet) or wall-distributed cooling to avoid local boiling at warm boundary layer")

print("\n=== Cryo-pack thermal-buffer rotation, corrected ===")
mcp=3350; fixed=1950; scal=mcp-fixed
for N in [1,2,5,10,20]:
    cyc=N*7.0
    duty=1.0 if N==1 else 6.0/7.0
    gap=0 if N==1 else cyc-6.0
    dT=1.4e3*gap*86400/C
    hw=(fixed+scal/duty)/N + 150
    print("  N=%2d: cycle %3.0f d, gap %3.0f d, swing %.2f K, HW/depot %.2f t -> $%.2f/kg (+ per-depot MLI $%.2f/kg)"%(N,cyc,gap,dT,hw/1e3,hw*X/M,2.5e3*X/M))
# hops between depots in same plane: small
# QD: repeated mate cycles -> wear/leak risk; N depots * visits

print("\n=== Super Heavy stripped SSTO ===")
# engines: Raptor 3 engine 1525 kg, installed 1720 kg
for rm in [27,30]:
    print("  removing %d engines: %.0f t engine + installed %.0f t"%(rm, rm*1.525, rm*1.720))
for isp in [340,345,350]:
  ve=isp*G0
  for dry in [275e3, 275e3-27*1720, 275e3-27*1720-15e3, 200e3]:
    rr=math.exp(9400/ve)
    mp=(3650e3 - dry*(rr-1))/(rr-1)
    dv=ve*math.log((dry+3650e3)/dry)
    print("   Isp %d, dry %.0f t: dv(empty) %.0f m/s, payload margin %.0f t"%(isp,dry/1e3,dv,mp/1e3))

print("\n=== vapor-cooled shield ===")
# ideal: vent vapor absorbs sensible heat; reduction factor
for nm,cp,hf,T1,T2 in [("LOX",920,213e3,90,250),("LCH4",2200,510e3,112,250)]:
    sens=cp*(T2-T1)
    print("  %s: sensible %.0f kJ/kg vs latent %.0f; ideal boil-off multiplier %.2f (%.0f%% reduction)"%(nm,sens/1e3,hf/1e3,hf/(hf+sens),100*(1-hf/(hf+sens))))
