Q=1400.; M=1500e3
R=3.6; fl=R/(1+R); fc=1-fl
# saturation T vs P (approx)
lox_sat={1:90.2,2:97.7,3:102.6,4:106.3,5:109.4,6:112.1}
ch4_sat={1:111.7,2:120.7,3:126.5,4:130.9,5:134.6,6:137.8}
cp_l={'lox':1700,'ch4':3480}
start={'pad':{'lox':66,'ch4':96},'deep':{'lox':60,'ch4':93},'tp':{'lox':54.36,'ch4':90.69}}
print("closed-tank sensible hold (days) until liquid reaches saturation at tank pressure limit")
for s,st in start.items():
  row=[]
  for P in (1,3,6):
    e = fl*cp_l['lox']*(lox_sat[P]-st['lox']) + fc*cp_l['ch4']*(ch4_sat[P]-st['ch4'])
    row.append(f"{P} bar: {e*M/(Q*86400):6.0f} d")
  print(f"  start {s:5s}: "+" | ".join(row))

# ---- TPS pin tile MLI audit ----
print("\nTPS-pin snap-on MLI tile audit")
A=1200.
for name,kgm2 in (("hand-wrapped MLI blanket 50L + cover",2.5/1200*1000),("tile: 1mm Al shell + MLI + pins/clips",2.7+2.0+0.5),("tile: 0.5mm steel shell + MLI + pins",3.9+2.0+0.5),("tile: carbon-composite shell 1mm + MLI",1.6+2.0+0.5)):
    print(f"  {name:42s}: {kgm2:.1f} kg/m2 -> {kgm2*A/1000:.1f} t")
# ascent loads: q ~30-35 kPa, MLI in vacuum only works if not crushed/ vented? 
# thermal bridges: pin penetrations
# pin density ~1 per tile; hex tile flat-to-flat ~0.3 m? area
import math
for flat in (0.25,0.30):
    a_tile = math.sqrt(3)/2*flat**2
    n=A/a_tile
    print(f"  hex tile {flat*100:.0f} cm flat-to-flat: area {a_tile*1e4:.0f} cm2 -> ~{n:.0f} tiles on {A:.0f} m2 (attachment points, each a thermal bridge + seam)")
