# density bonus (approx saturated densities)
lox={90.2:1141, 77:1207, 66:1241, 60:1258, 54.4:1274}
ch4={111.7:422.6, 100:439, 96:444.5, 93:448.5, 90.7:451.5}
base_l, base_c = lox[90.2], ch4[111.7]
for name,(tl,tc) in {'pad subcool 66/96':(66,96),'deep 60/93':(60,93),'triple pt 54.4/90.7':(54.4,90.7)}.items():
    gl=lox[tl]/base_l-1; gc=ch4[tc]/base_c-1
    # volume-limited: tank volumes fixed; O/F volume ratio
    print(f"{name}: LOX density +{gl*100:.1f}%, LCH4 +{gc*100:.1f}% -> ~{(0.78*gl+0.22*gc)*100:.1f}% more propellant per tanker by volume (volume split ~78/22)")
# slush solid density
print("slush 50%: LOX solid ~1300+ kg/m3, extra few % density")

# subcooling survival: heat absorbed during ascent + tanker loiter
# assume tanker MLI similar? unknown. Compute energy to erase subcooling of 150 t tanker load
R=3.6; fl=R/(1+R); fc=1-fl
e = fl*1700*(90.2-66)+fc*3480*(111.7-96)
print(f"subcool enthalpy pad case {e/1e3:.1f} kJ/kg; for 150 t tanker load = {e*150e3/1e9:.2f} GJ")
for Q,lab in ((5e3,'5 kW'),(20e3,'20 kW'),(50e3,'50 kW')):
    print(f"  tanker heat leak {lab}: subcooling erased in {e*150e3/Q/86400:.1f} days")
