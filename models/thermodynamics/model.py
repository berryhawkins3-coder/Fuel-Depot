import math
# ---------- constants ----------
M_DEPOT = 1500e3          # kg propellant
A = 1200.0               # m2 tank surface
Q_MLI = 1400.0           # W, baseline Proposal 1 heat leak
R = 3.6                  # O/F mass ratio LOX:LCH4 (approx Raptor)
f_lox = R/(1+R); f_ch4 = 1-f_lox
# fluid properties (approx, NIST-like)
props = {
 'LOX':  dict(Tb=90.2, Tt=54.36, cp_l=1700., hfg=213e3, hfus=13.9e3, rho=1141.),
 'LCH4': dict(Tb=111.7, Tt=90.69, cp_l=3480., hfg=511e3, hfus=58.7e3, rho=422.6),
}
cp_v = {'LOX':920., 'LCH4':2100.}   # vapor cp J/kgK

def hfg_mix():
    return f_lox*props['LOX']['hfg'] + f_ch4*props['LCH4']['hfg']
hmix = hfg_mix()
bo_day = Q_MLI*86400/hmix
print(f"mixture latent heat {hmix/1e3:.0f} kJ/kg; MLI baseline boil-off {bo_day:.0f} kg/day = {bo_day/M_DEPOT*100:.4f} %/day")

print("\n=== 1. VAPOR-COOLED SHIELD ===")
# Ideal single-shield limit: vent gas leaves at outer boundary Tw, carrying sensible heat
for Tw in (220., 250., 300.):
    red = {}
    for f in props:
        sens = cp_v[f]*(Tw - props[f]['Tb'])
        red[f] = sens/(props[f]['hfg']+sens)
    redmix = (f_lox*props['LOX']['hfg']*red['LOX'] + f_ch4*props['LCH4']['hfg']*red['LCH4'])/hmix
    print(f"exit {Tw:.0f} K: ideal reduction LOX {red['LOX']*100:.1f}%  LCH4 {red['LCH4']*100:.1f}%  mix {redmix*100:.1f}%")
# realistic: literature LO2 22.7%, LCH4 20.3% (Jiang et al.), LN2 experiment 19.6%
real = (f_lox*props['LOX']['hfg']*0.227 + f_ch4*props['LCH4']['hfg']*0.203)/hmix
new = bo_day*(1-real)
print(f"realistic mix reduction {real*100:.1f}% -> {new:.0f} kg/day = {new/M_DEPOT*100:.4f} %/day; saved {bo_day-new:.0f} kg/day")
# VCS mass: 0.3 mm Al shield 1200 m2 + channels/plumbing
m_shield = A*0.0003*2700
print(f"Al shield 0.3 mm over {A:.0f} m2 = {m_shield:.0f} kg (+plumbing ~300-500 kg total)")
# value: propellant saved per 30 d / 90 d at delivered cost
for c in (200, 1000):
    print(f"  saved value at ${c}/kg delivered: 30d ${(bo_day-new)*30*c/1e6:.2f}M, 90d ${(bo_day-new)*90*c/1e6:.2f}M; per kg stored(30d) ${(bo_day-new)*30*c/M_DEPOT:.3f} $/kg")

print("\n=== 3. SUBCOOLING / SLUSH ===")
# sensible heat capacity of bulk below boiling point, per kg mixture, weighted
def cap_subcool(T_lox, T_ch4):
    return f_lox*props['LOX']['cp_l']*(props['LOX']['Tb']-T_lox) + f_ch4*props['LCH4']['cp_l']*(props['LCH4']['Tb']-T_ch4)
def cap_slush(s_lox, s_ch4):  # at triple point + solid fraction
    return (f_lox*(props['LOX']['cp_l']*(props['LOX']['Tb']-props['LOX']['Tt']) + s_lox*props['LOX']['hfus'])
          + f_ch4*(props['LCH4']['cp_l']*(props['LCH4']['Tb']-props['LCH4']['Tt']) + s_ch4*props['LCH4']['hfus']))
cases = {
 'NBP (sat.)': 0.0,
 'SpaceX pad subcool LOX 66K / CH4 96K': cap_subcool(66, 96),
 'deep subcool LOX 60K / CH4 93K': cap_subcool(60, 93),
 'triple-point liquid LOX 54.4K / CH4 90.7K': cap_subcool(54.36, 90.69),
 'slush 30% solid': cap_slush(0.3, 0.3),
 'slush 50% solid': cap_slush(0.5, 0.5),
}
for k,v in cases.items():
    E = v*M_DEPOT
    days = E/(Q_MLI*86400)
    print(f"{k:45s}: {v/1e3:6.1f} kJ/kg -> {E/1e9:5.2f} GJ -> zero-vent hold {days:5.1f} days at 1.4 kW; bare tank {E/(139e3*86400):5.2f} d")
# caveat: heat leak rises as tank gets colder (small)

print("\n=== 4. BOIL-OFF FOR STATION KEEPING ===")
mu=3.986e14; Re=6371e3
for alt, rho in ((350e3, 1.0e-11), (350e3, 3.0e-12), (500e3, 5e-13)):
    r = Re+alt; v=math.sqrt(mu/r)
    for CdA, label in ((280., 'broadside 9x60 m'), (64., 'nose-first ~9 m dia')):
        D = 0.5*rho*v*v*2.2*CdA
        for isp, il in ((70,'cold gas ~70s'), (130,'warm gas/resistojet ~130s')):
            mdot = D/(isp*9.80665)
            print(f"alt {alt/1e3:.0f} km rho {rho:.0e} {label:20s} drag {D*1e3:6.1f} mN {il:24s}: {mdot*86400:6.2f} kg/day")
